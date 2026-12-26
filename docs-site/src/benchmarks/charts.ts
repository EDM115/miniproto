import measurements from "../measurements.json";
import network from "./network.json";

const { local, delayed } = network;
const { medians } = measurements;
const units = (values: Record<string, number>, divisor: number) =>
  Object.fromEntries(Object.entries(values).map(([id, value]) => [id, value / divisor]));
const omitted =
  "The grammers sender used here accepts one call at a time. We left it out of the concurrent run.";
const rtt =
  "With 25 ms added in each direction, a single 512 KiB part spends most of its time waiting for the reply.";
const immediate =
  "One request at a time over encrypted TCP on the same host. These rates include the local server and a byte check.";
const files = [
  { data: local, name: "Local", width: 1, note: immediate },
  { data: delayed, name: "50 ms", width: 1, note: rtt },
  {
    data: delayed,
    name: "50 ms, four in flight",
    width: 4,
    note: "Four overlapping requests share the same socket. " + omitted,
  },
] as const;

export const transfers = (["download", "upload"] as const).flatMap((direction) =>
  files.flatMap(({ data, name, width, note }) => {
    const table: Record<string, Record<string, number>> = data;
    const title = (direction === "download" ? "Download" : "Upload") + " · " + name;
    return [
      { title, unit: "MiB/s", higher: true, values: table[direction + width], note },
      {
        title: "CPU cost · " + title.toLowerCase(),
        unit: "s/GiB",
        values: table["cpu" + direction + width],
        note:
          "Client CPU seconds per GiB of file data, normalized from the measured parts. " +
          (width === 4 ? omitted : "Server CPU is excluded."),
      },
    ];
  }),
);

export const calls = [local, delayed].flatMap((data) => [
  {
    title: "One request at a time",
    unit: "calls/s",
    higher: true,
    digits: 0,
    values: data.calls1,
    note:
      data === delayed
        ? "All six clients completed about 19 calls per second. Most of the time went into the 50 ms round trip. Try 16 callers on the same connection."
        : "miniproto took " +
          data.time1.miniproto +
          " ms per call. This is the median of six run averages.",
  },
  {
    title: "Client CPU per call · one caller",
    unit: "µs",
    digits: 1,
    values: data.cpu1,
    note: "CPU time includes preparing the request and processing the reply. Time asleep and work on the server don’t count.",
  },
  {
    title: "16 calls in flight",
    unit: "calls/s",
    higher: true,
    digits: 0,
    values: data.calls16,
    note: "Aggregate throughput across 16 callers on one connection. " + omitted,
  },
  {
    title: "Client CPU per call · 16 in flight",
    unit: "µs",
    digits: 1,
    values: data.cpu16,
    note: omitted,
  },
]);

export const startup = [
  {
    title: "Import and prepare the first call",
    unit: "ms",
    values: medians.first_ms,
    note: "The timer stops when help.getConfig() is ready to send. Libraries that load more code upfront may spend less time on a later call.",
  },
  {
    title: "Peak resident memory at the first call",
    unit: "MiB",
    values: medians.peak_mib,
    note: "This includes Python and its shared libraries. A process that already imports a client has paid some of this cost.",
  },
];

export const codecs = [
  {
    title: "Encode a history request",
    unit: "ns",
    digits: 1,
    values: medians.history,
    note: "messages.getHistory() carries a nested channel address, a page size and offsets. The request fits in 56 bytes.",
  },
  {
    title: "Read a file hash",
    unit: "ns",
    digits: 1,
    values: medians.hash,
    note: "Read a 52-byte fileHash record containing a digest the server has already computed.",
  },
  {
    title: "Encode a 512 KiB upload part",
    unit: "µs",
    values: units(medians.upload, 1000),
    note: "Each call builds a complete upload.saveFilePart() request with an independent output buffer.",
  },
  {
    title: "Read a 512 KiB CDN reply",
    unit: "µs",
    values: units(medians.cdn, 1000),
    note: "Each caller keeps the file bytes independently of the input packet. A reader that returns a view pays for a copy here.",
  },
];
