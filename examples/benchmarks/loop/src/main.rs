use auragram::mtproto::{AuthKey, Session, SessionHandle, TransportMode, auth_key_id};
use futures::future::join_all;
use std::{
    fs,
    io::{self, Write},
    time::{Duration, Instant},
};

async fn open(port: u16) -> SessionHandle {
    let key = std::array::from_fn(|i| i as u8);
    let auth = AuthKey {
        key,
        key_id: auth_key_id(&key),
        server_salt: 0x1111222233334444,
        server_time: 0,
    };
    Session::connect("127.0.0.1", port, auth, TransportMode::Intermediate)
        .await
        .unwrap()
}

use auragram::{functions, tl::TlRead, types};
enum Q {
    State(functions::UpdatesGetState),
    Down(functions::UploadGetFile),
    Up(functions::UploadSaveFilePart),
}
impl Q {
    fn read(data: &[u8]) -> Self {
        let mut cur = &data[4..];
        match data[0] {
            0x2a => Self::State(<functions::UpdatesGetState>::read_body(&mut cur).unwrap()),
            0xbe => Self::Down(<functions::UploadGetFile>::read_body(&mut cur).unwrap()),
            0x21 => Self::Up(<functions::UploadSaveFilePart>::read_body(&mut cur).unwrap()),
            _ => panic!(),
        }
    }
}
async fn worker(client: &Session, query: &Q, expected: &[u8], n: usize) {
    let wait = Duration::from_secs(8);
    for _ in 0..n {
        match query {
            Q::State(q) => {
                let response: types::UpdatesState = client.invoke(q, wait).await.unwrap();
                let types::UpdatesState::UpdatesState(r) = response;
                assert_eq!((r.pts, r.qts, r.seq, r.unread_count), (111, 55, 3, 5));
            }
            Q::Down(q) => {
                let response: types::UploadFile = client.invoke(q, wait).await.unwrap();
                if let types::UploadFile::UploadFile(item) = response {
                    assert_eq!(item.bytes.0.as_slice(), &expected[16..]);
                } else {
                    panic!()
                }
            }
            Q::Up(q) => {
                let result: bool = client.invoke(q, wait).await.unwrap();
                assert!(result);
            }
        }
    }
}

fn cpu_ns() -> u64 {
    let mut t = libc::timespec {
        tv_sec: 0,
        tv_nsec: 0,
    };
    assert_eq!(
        unsafe { libc::clock_gettime(libc::CLOCK_PROCESS_CPUTIME_ID, &mut t) },
        0
    );
    t.tv_sec as u64 * 1_000_000_000 + t.tv_nsec as u64
}

#[tokio::main(flavor = "current_thread")]
async fn main() {
    let a: Vec<String> = std::env::args().collect();
    let port = a[1].parse().unwrap();
    let name = &a[2];
    let width: usize = a[3].parse().unwrap();
    let n: usize = a[4].parse().unwrap();
    let warmup: usize = a[5].parse().unwrap();
    let query = Q::read(&fs::read(format!("{name}.query")).unwrap());
    let expected = fs::read(format!("{name}.result")).unwrap();
    if n == 0 {
        let mut handles = Vec::new();
        for _ in 0..width {
            let handle = open(port).await;
            worker(&handle.session(), &query, &expected, 1).await;
            handles.push(handle);
        }
        tokio::time::sleep(Duration::from_millis(100)).await;
        assert!(handles.iter().all(|h| !h.session().is_closed()));
        println!("ready");
        io::stdout().flush().unwrap();
        io::stdin().read_line(&mut String::new()).unwrap();
        for handle in handles {
            handle.stop().await;
        }
        return;
    }
    let handle = open(port).await;
    let client = handle.session();
    let batch =
        |count: usize| join_all((0..width).map(|_| worker(&client, &query, &expected, count)));
    batch(warmup).await;
    let cpu = cpu_ns();
    let start = Instant::now();
    batch(n).await;
    let ns = start.elapsed().as_nanos();
    println!("{} {}", ns, cpu_ns() - cpu);
    handle.stop().await;
}
