use auragram::{tl::TlRead, types as enums};
use std::{
    collections::HashMap,
    io::{self, Read, Write},
    thread,
    time::Duration,
};
fn verify(msg: &enums::Message, want: i32) {
    let enums::Message::Message(m) = msg else {
        panic!()
    };
    let enums::Peer::PeerUser(peer) = m.peer_id.as_ref() else {
        panic!()
    };
    assert_eq!(peer.user_id, 5000);
    assert_eq!(m.id, want);
    assert_eq!(m.entities.as_ref().unwrap().len(), 2);
    assert_eq!(m.message, format!("Hello 👋 {want:08}"));
}
fn main() {
    let pause = Duration::from_millis(std::env::args().nth(1).unwrap().parse().unwrap());
    let mut peers: HashMap<i64, i64> = (1..=10000).map(|id| (id, id + 100)).collect();
    peers.insert(5000, 123456);
    let users = |items: &[enums::User]| {
        let enums::User::User(u) = &items[0] else {
            panic!()
        };
        assert_eq!(u.id, 5000);
        assert_eq!(u.access_hash, Some(peers[&u.id]));
    };
    let mut input = io::stdin().lock();
    let mut out = io::stdout().lock();
    let mut counter = 1;
    let mut page = 50;
    writeln!(out, "0").unwrap();
    out.flush().unwrap();
    let mut header = [0u8; 4];
    loop {
        if input.read(&mut header[..1]).unwrap() == 0 {
            break;
        }
        input.read_exact(&mut header[1..]).unwrap();
        let n = u32::from_le_bytes(header) as usize;
        assert!(n <= 1 << 20);
        let mut data = vec![0u8; n];
        input.read_exact(&mut data).unwrap();
        if data[..4] == 0x74ae4240u32.to_le_bytes() {
            let enums::Updates::Updates(obj) = enums::Updates::read_body(&mut &data[..]).unwrap()
            else {
                panic!()
            };
            users(&obj.users);
            assert_eq!(obj.updates.len(), 10);
            for update in obj.updates {
                counter += 1;
                let enums::Update::UpdateNewMessage(u) = update else {
                    panic!()
                };
                assert_eq!(u.pts, counter);
                verify(&u.message, counter);
            }
            if !pause.is_zero() {
                thread::sleep(pause)
            }
            writeln!(out, "{counter}").unwrap();
        } else {
            let enums::MessagesMessages::MessagesMessages(obj) =
                enums::MessagesMessages::read_body(&mut &data[..]).unwrap()
            else {
                panic!()
            };
            users(&obj.users);
            assert_eq!(obj.messages.len(), 50);
            for (i, m) in obj.messages.iter().enumerate() {
                verify(m, page - i as i32)
            }
            writeln!(out, "-{page}").unwrap();
            page = 150 - page;
        }
        out.flush().unwrap();
    }
}
