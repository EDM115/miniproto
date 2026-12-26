import L from "long";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { LogManager } from "./node_modules/@mtcute/core/utils/logger.js";
import { SessionConnection } from "./node_modules/@mtcute/core/network/session-connection.js";
import { ServerSaltManager } from "./node_modules/@mtcute/core/network/server-salt.js";
import { NodeCryptoProvider } from "./node_modules/@mtcute/node/utils/crypto.js";
import { NodePlatform } from "./node_modules/@mtcute/node/utils/platform.js";
import { TcpTransport } from "./node_modules/@mtcute/node/utils/tcp.js";
import { __tlWriterMap as w } from "./node_modules/@mtcute/core/tl/binary/writer.js";
import { __tlReaderMap as r } from "./node_modules/@mtcute/core/tl/binary/reader.js";
const [port, name, width, n, warmup] = process.argv.slice(2);
const req = {
  state: { _: "updates.getState" },
  download: {
    _: "upload.getFile",
    location: {
      _: "inputDocumentFileLocation",
      id: L.fromInt(100),
      accessHash: L.fromInt(200),
      fileReference: new Uint8Array(),
      thumbSize: "",
    },
    offset: 0,
    limit: 524288,
  },
  upload: {
    _: "upload.saveFilePart",
    fileId: L.fromInt(33),
    filePart: 0,
    bytes: readFileSync("part.bin"),
  },
}[name];
const payload = readFileSync("part.bin");
const crypto = new NodeCryptoProvider();
await crypto.initialize();
const platform = new NodePlatform();
const log = new LogManager(undefined, platform);
log.level = 0;
const salts = new ServerSaltManager();
const salt = L.fromString("1111222233334444", true, 16);
salts.currentSalt = salt;
salts.setFutureSalts(
  [1, 2].map((i) => ({
    validSince: Math.round(Date.now() / 1000) + i * 1800,
    validUntil: Math.round(Date.now() / 1000) + (i + 1) * 1800,
    salt,
  })),
);
const con = new SessionConnection(
  {
    platform,
    crypto,
    transport: new TcpTransport(),
    dc: { id: 2, ipAddress: "127.0.0.1", port: Number(port) },
    testMode: false,
    layer: 236,
    pingInterval: 90000,
    isMainConnection: false,
    isMainDcConnection: true,
    readerMap: r,
    writerMap: w,
    salts,
    reconnectionStrategy: () => false,
  },
  log,
);
con._session._authKey.setup(Uint8Array.from({ length: 256 }, (_, i) => i));
con._session.initConnectionCalled = true;
con.onError.add((err) => console.error(err));
const timeout = setTimeout(() => process.exit(2), 15000);
await new Promise((resolve) => {
  con.onUsable.add(resolve);
  con.connect();
});
async function worker(count) {
  for (let i = 0; i < count; i++) {
    const out = await con.sendRpc(req, 8000);
    if (name === "state")
      assert(out.pts === 111 && out.qts === 55 && out.seq === 3 && out.unreadCount === 5);
    else if (name === "download") assert(payload.equals(out.bytes));
    else assert(out === true);
  }
}
const batch = (count) => Promise.all(Array.from({ length: Number(width) }, () => worker(count)));
await batch(+warmup);
const cpu = process.cpuUsage(),
  start = process.hrtime.bigint();
await batch(+n);
const elapsed = Number(process.hrtime.bigint() - start),
  used = process.cpuUsage(cpu);
console.log(elapsed, (used.user + used.system) * 1000);
await con.destroy();
salts.destroy();
clearTimeout(timeout);
process.exit(0);
