use grammers_mtproto::{mtp, transport::Intermediate};
use grammers_mtsender::{Sender, ServerAddr};
use grammers_tl_types::{enums, functions, types};
use std::time::Instant;
fn cpu_ns() -> u64 {
    let mut value = libc::timespec {
        tv_sec: 0,
        tv_nsec: 0,
    };
    assert_eq!(
        unsafe { libc::clock_gettime(libc::CLOCK_PROCESS_CPUTIME_ID, &mut value) },
        0
    );
    value.tv_sec as u64 * 1000000000 + value.tv_nsec as u64
}
#[tokio::main(flavor = "current_thread")]
async fn main() {
    let a: Vec<String> = std::env::args().collect();
    assert_eq!(a[3], "1");
    let addr = ServerAddr::Tcp {
        address: format!("127.0.0.1:{}", a[1]).parse().unwrap(),
    };
    let key = std::array::from_fn(|i| i as u8);
    let enc = mtp::Encrypted::build()
        .first_salt(0x1111222233334444)
        .finish(key);
    let mut s = Sender::connect(Intermediate::new(), enc, addr)
        .await
        .unwrap();
    let data = std::fs::read("part.bin").unwrap();
    let up = functions::upload::SaveFilePart {
        file_id: 33,
        file_part: 0,
        bytes: data.clone(),
    };
    let down = functions::upload::GetFile {
        precise: false,
        cdn_supported: false,
        location: enums::InputFileLocation::InputDocumentFileLocation(
            types::InputDocumentFileLocation {
                id: 100,
                access_hash: 200,
                file_reference: vec![],
                thumb_size: String::new(),
            },
        ),
        offset: 0,
        limit: 524288,
    };
    let state = functions::updates::GetState {};
    for (i, n) in [a[5].parse::<usize>().unwrap(), a[4].parse().unwrap()]
        .into_iter()
        .enumerate()
    {
        let cpu = cpu_ns();
        let start = Instant::now();
        for _ in 0..n {
            match a[2].as_str() {
                "state" => {
                    let enums::updates::State::State(r) = s.invoke(&state).await.unwrap();
                    assert_eq!((r.pts, r.qts, r.seq, r.unread_count), (111, 55, 3, 5));
                }
                "upload" => {
                    assert!(s.invoke(&up).await.unwrap());
                }
                "download" => {
                    if let enums::upload::File::File(r) = s.invoke(&down).await.unwrap() {
                        assert_eq!(r.bytes, data);
                    } else {
                        panic!()
                    }
                }
                _ => panic!(),
            }
        }
        if i == 1 {
            println!("{} {}", start.elapsed().as_nanos(), cpu_ns() - cpu);
        }
    }
    s.disconnect().await.unwrap()
}
