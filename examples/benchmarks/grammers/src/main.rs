//! Encode the same requests and decode the same replies as the Python comparison.

use std::{hint::black_box, io::Write, time::Instant};

use grammers_tl_types::{Deserializable, Serializable, enums, functions, types};

fn measure<T>(iterations: usize, op: impl Fn() -> T) -> f64 {
    for _ in 0..iterations / 10 {
        black_box(op());
    }
    let start = Instant::now();
    for _ in 0..iterations {
        black_box(op());
    }
    start.elapsed().as_secs_f64() * 1e9 / iterations as f64
}

fn main() {
    let history = functions::messages::GetHistory {
        peer: enums::InputPeer::Channel(types::InputPeerChannel {
            channel_id: 123,
            access_hash: 456,
        }),
        offset_id: 51,
        offset_date: 0,
        add_offset: 0,
        limit: 100,
        max_id: 0,
        min_id: 0,
        hash: 0,
    };
    let part = functions::upload::SaveFilePart {
        file_id: 42,
        file_part: 3,
        bytes: vec![0x61; 524288],
    };
    let hash = enums::FileHash::Hash(types::FileHash {
        offset: 0,
        limit: 524288,
        hash: vec![0x62; 32],
    })
    .to_bytes();
    let cdn = enums::upload::CdnFile::File(types::upload::CdnFile {
        bytes: vec![0x63; 524288],
    })
    .to_bytes();
    if std::env::args().nth(1).as_deref() == Some("--verify") {
        let mut out = std::io::stdout().lock();
        for bytes in [
            history.to_bytes(),
            part.to_bytes(),
            enums::FileHash::from_bytes(&hash).unwrap().to_bytes(),
            enums::upload::CdnFile::from_bytes(&cdn).unwrap().to_bytes(),
        ] {
            out.write_all(&bytes).unwrap();
        }
        return;
    }
    let results = [
        measure(100_000, || black_box(&history).to_bytes()),
        measure(2048, || black_box(&part).to_bytes()),
        measure(100_000, || {
            enums::FileHash::from_bytes(black_box(&hash)).unwrap()
        }),
        measure(2048, || {
            enums::upload::CdnFile::from_bytes(black_box(&cdn)).unwrap()
        }),
    ];
    println!("{results:?}");
}
