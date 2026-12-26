use auragram::{
    functions,
    tl::{TlObject, TlRead, TlWrite},
    types,
};
use std::{hint::black_box, io::Write, time::Instant};
fn run<T>(n: usize, op: impl Fn() -> T) -> f64 {
    for _ in 0..n / 10 {
        black_box(op());
    }
    let a = Instant::now();
    for _ in 0..n {
        black_box(op());
    }
    a.elapsed().as_secs_f64() * 1e9 / n as f64
}
fn decode<T: TlRead>(b: &[u8]) -> T {
    T::read_body(&mut &b[..]).unwrap()
}
fn main() {
    let data = std::fs::read("fixtures.bin").unwrap();
    let history = decode::<functions::MessagesGetHistory>(&data[4..56]);
    let upload = decode::<functions::UploadSaveFilePart>(&data[60..524364]);
    let h = &data[524364..524416];
    let c = &data[524416..];
    if std::env::args().nth(1).as_deref() == Some("--verify") {
        let mut out = std::io::stdout().lock();
        for v in [
            history.object_vec(),
            upload.object_vec(),
            decode::<types::FileHash>(h).write_vec(),
            decode::<types::UploadCdnFile>(c).write_vec(),
        ] {
            out.write_all(&v).unwrap();
        }
        return;
    }
    let results = [
        run(100000, || black_box(&history).object_vec()),
        run(2048, || black_box(&upload).object_vec()),
        run(100000, || decode::<types::FileHash>(black_box(h))),
        run(2048, || decode::<types::UploadCdnFile>(black_box(c))),
    ];
    println!("{results:?}");
}
