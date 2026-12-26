import fs from "node:fs";
import { performance } from "node:perf_hooks";
const lib = process.argv[2];
const data = fs.readFileSync("fixtures.bin");
const hash = Buffer.from(data.subarray(524364, 524416)),
  cdn = Buffer.from(data.subarray(524416));
const body = Buffer.alloc(524288, 97);
let enc, dec, hist, part;
if (lib === "mtcute") {
  const { TlBinaryWriter: W, TlBinaryReader: R } = await import("@mtcute/tl-runtime");
  const { __tlWriterMap: w } = await import("./node_modules/@mtcute/core/tl/binary/writer.js");
  const { __tlReaderMap: r } = await import("./node_modules/@mtcute/core/tl/binary/reader.js");
  const { default: L } = await import("long");
  enc = (obj) => W.serializeObject(w, obj);
  dec = (bytes) => R.deserializeObject(r, bytes);
  hist = {
    _: "messages.getHistory",
    peer: { _: "inputPeerChannel", channelId: 123, accessHash: L.fromNumber(456) },
    offsetId: 51,
    offsetDate: 0,
    addOffset: 0,
    limit: 100,
    maxId: 0,
    minId: 0,
    hash: L.ZERO,
  };
  part = { _: "upload.saveFilePart", fileId: L.fromNumber(42), filePart: 3, bytes: body };
} else if (lib === "mtkruto") {
  const { Api } = await import("@mtkruto/node");
  enc = (obj) => Api.serializeObject(obj);
  dec = (bytes) => Api.deserializeType("X", bytes);
  hist = {
    _: "messages.getHistory",
    peer: { _: "inputPeerChannel", channel_id: 123n, access_hash: 456n },
    offset_id: 51,
    offset_date: 0,
    add_offset: 0,
    limit: 100,
    max_id: 0,
    min_id: 0,
    hash: 0n,
  };
  part = { _: "upload.saveFilePart", file_id: 42n, file_part: 3, bytes: body };
} else {
  const { Api } = await import("teleproto");
  const { BinaryReader } = await import("teleproto/extensions/BinaryReader");
  const { default: B } = await import("big-integer");
  enc = (obj) => obj.getBytes();
  dec = (bytes) => new BinaryReader(bytes).tgReadObject();
  hist = new Api.messages.GetHistory({
    peer: new Api.InputPeerChannel({ channelId: B(123), accessHash: B(456) }),
    offsetId: 51,
    offsetDate: 0,
    addOffset: 0,
    limit: 100,
    maxId: 0,
    minId: 0,
    hash: B.zero,
  });
  part = new Api.upload.SaveFilePart({ fileId: B(42), filePart: 3, bytes: body });
}
const own = (bytes, key) => {
  const obj = dec(bytes);
  if (obj[key].buffer === bytes.buffer) obj[key] = Buffer.from(obj[key]);
  return obj;
};
const ops = [() => enc(hist), () => enc(part), () => own(hash, "hash"), () => own(cdn, "bytes")];
if (process.argv.includes("--verify")) {
  const raw = dec(cdn);
  console.error("borrows bytes", raw.bytes.buffer === cdn.buffer);
  process.stdout.write(Buffer.concat(ops.map((op, i) => (i < 2 ? op() : enc(op())))));
} else {
  const times = ops.map((op, i) => {
    const n = i % 2 === 0 ? 100000 : 2048;
    for (let j = 0; j < Math.ceil(n / 10); j++) globalThis.x = op();
    const t = performance.now();
    for (let j = 0; j < n; j++) globalThis.x = op();
    return ((performance.now() - t) * 1e6) / n;
  });
  console.log(JSON.stringify(times));
}
