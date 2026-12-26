import { runs, type Run, type Scenario } from "./load.ts";
import storage from "./storage.json";

const data: Record<string, Record<string, number>> = storage;
const headline: Record<Scenario, string> = {
  delivery: "Encrypted Python clients",
  replay: "Raw replay",
};
const tasks: Scenario[] = ["delivery", "replay"];
const measures: [
  string,
  keyof Pick<Run, "median" | "worst" | "meanCpu" | "peak">,
  string,
  string,
][] = [
  ["Median burst", "median", "ms", "Median time to clear the ten bursts of 2,000 messages each."],
  [
    "Slowest burst",
    "worst",
    "ms",
    "The longest wait across the same ten bursts. A slow outlier may hardly change the median.",
  ],
  [
    "Busy CPU",
    "meanCpu",
    "%",
    "Mean process CPU during the 30 seconds at 2,000 messages per second. One busy core is 100%.",
  ],
  [
    "Peak memory",
    "peak",
    "MiB",
    "Highest resident memory reading among 481 observations, including the runtime and shared pages.",
  ],
];
export const burstOptions = measures.map(([title]) => title);
const profiles = ["fast handler", "pause every tenth message"];
export const bursts = tasks.flatMap((task) =>
  profiles.flatMap((profile, i) =>
    measures.map(([metric, key, unit, note]) => ({
      title: metric + " · " + headline[task] + " · " + profile,
      unit,
      tuned: task === "delivery",
      values: Object.fromEntries(Object.entries(runs[task]).map(([k, v]) => [k, v[i][key]])),
      note:
        note +
        (task === "delivery"
          ? " PyroBlack uses immediate cache writes."
          : " These clients decoded the same bytes over pipes."),
    })),
  ),
);
export const historyOptions = ["Before traffic", "300/s", "2,000/s", "Bursts", "After traffic"];
export const historyReads = profiles.flatMap((profile, i) =>
  historyOptions.map((phase, j) => ({
    title: "History p95 · " + phase + " · " + profile,
    unit: "ms",
    tuned: true,
    values: Object.fromEntries(
      Object.entries(runs.delivery).map(([k, v]) => [k, v[i].historyTail[j]]),
    ),
    note: "95% of the 50-message pages started in this phase finished within the time shown for each client. PyroBlack uses immediate cache writes.",
  })),
);
const operations = [
  ["Login", "login_read", "Read the login without asking for the peer directory."],
  ["Cursor", "cursor_commit", "Commit a new update cursor while keeping every saved peer."],
  ["One peer", "sparse_peer_read", "Read one saved peer by ID."],
  ["Save peer", "sparse_peer_commit", "Change one saved peer and commit the change."],
  ["All peers", "full_snapshot", "Read the full session snapshot including all saved peers."],
];
export const storageNames = operations.map(([title]) => title);
export const stores: Record<string, [string, string]> = {
  memory_100: ["Memory · 100", ""],
  memory_10000: ["Memory · 10,000", ""],
  sqlite_100: ["SQLite · 100", ""],
  sqlite_10000: ["SQLite · 10,000", ""],
};
export const sessionViews = ["warm", "cold"].flatMap((state) =>
  operations.map(([label, key, note]) => ({
    title: label + " · " + state + " session",
    unit: "µs",
    values: data[key + "_" + state],
    note:
      note +
      (state === "cold"
        ? " Opening encrypted SQLite also includes key derivation."
        : " Each sample reuses the same session cache."),
  })),
);
