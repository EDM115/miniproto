import assert from "node:assert/strict";
import { setTimeout as sleep } from "node:timers/promises";
const name = process.argv[2],
  pause = Number(process.argv[3]);
let decode;
if (name === "mtcute") {
  const { TlBinaryReader } = await import("@mtcute/tl-runtime");
  const { __tlReaderMap } = await import("./node_modules/@mtcute/core/tl/binary/reader.js");
  decode = (data) => TlBinaryReader.deserializeObject(__tlReaderMap, data);
} else if (name === "mtkruto") {
  const { Api } = await import("@mtkruto/node");
  decode = (data) => Api.deserializeType("X", data);
} else {
  const { BinaryReader } = await import("teleproto/extensions/BinaryReader");
  decode = (data) => new BinaryReader(data).tgReadObject();
}
const peers = new Map(
  Array.from({ length: 10000 }, (_, i) => [i + 1, i + 1 === 5000 ? 123456 : i + 101]),
);
function verify(msg, expected) {
  const peer = msg.peerId ?? msg.peer_id;
  assert(
    msg.id === expected &&
      msg.entities.length === 2 &&
      Number(peer.userId ?? peer.user_id) === 5000 &&
      msg.message === "Hello 👋 " + String(expected).padStart(8, "0"),
  );
}
let last = 1,
  page = 50,
  pending = Buffer.alloc(0);
console.log(0);
for await (const chunk of process.stdin) {
  pending = pending.length ? Buffer.concat([pending, chunk]) : chunk;
  while (pending.length >= 4) {
    const n = pending.readUInt32LE(0);
    if (pending.length < n + 4) break;
    const obj = decode(pending.subarray(4, n + 4));
    pending = pending.subarray(4 + n);
    const user = obj.users[0];
    assert(
      Number(user.id) === 5000 && Number(user.accessHash ?? user.access_hash) === peers.get(5000),
    );
    if (obj.updates) {
      assert(obj.updates.length === 10);
      for (const row of obj.updates) {
        verify(row.message, ++last);
        assert(row.pts === last);
      }
      if (pause) await sleep(pause);
      process.stdout.write(last + "\n");
    } else {
      assert(obj.messages.length === 50);
      obj.messages.forEach((msg, i) => verify(msg, page - i));
      process.stdout.write(-page + "\n");
      page = 150 - page;
    }
  }
}
assert(pending.length === 0);
