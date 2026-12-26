import measurements from "../measurements.json";
import { codecs, startup } from "./charts.ts";
import { labels } from "./clients.ts";
import live from "./live.json";
import { runs, label as clientName, type Scenario } from "./load.ts";
import network from "./network.json";
import { sessionViews, stores } from "./scenarios.ts";

type Column = [string, Record<string, number>];

function table(headings: string[], rows: (number | string)[][]) {
  const row = (cells: (number | string)[]) => "| " + cells.join(" | ") + " |";
  return [row(headings), row(headings.map(() => "---")), ...rows.map(row)].join("\n");
}

function compare(columns: Column[]) {
  const releases: Record<string, string> = measurements.versions;
  const number = new Intl.NumberFormat("en-US", { useGrouping: false, maximumFractionDigits: 3 });
  const clients = new Set(columns.flatMap(([, values]) => Object.keys(values)));
  return table(
    ["Client", ...columns.map(([name]) => name)],
    Array.from(clients, (id) => [
      labels[id][0] + " " + releases[id],
      ...columns.map(([, values]) => (values[id] === undefined ? "—" : number.format(values[id]))),
    ]),
  );
}

/** Present the chart measurements in the plain Markdown and full-text exports */
export function benchmarkTables() {
  const sections = [
    "## Traffic",
    "Each client checked 89,000 messages in order and processed 480 history pages of 50 messages. The second profile slept for 2 ms after each tenth message. The two-minute schedule starts with 10 quiet seconds, then 30 seconds at 300 messages/s, 30 seconds at 2,000/s, 30 seconds of bursts and 20 quiet seconds.",
    "## Bursts",
    "Each row summarizes one run, including ten bursts of 2,000 messages. CPU is the mean during 30 seconds at 2,000 messages per second. Peak memory is the largest of 481 resident memory readings.",
  ];
  for (const task of ["delivery", "replay"] as Scenario[]) {
    sections.push(
      task === "delivery" ? "### Encrypted Python clients" : "### Raw replay",
      task === "delivery"
        ? "Measured from encrypted server writes to the application handler. PyroBlack 3.1.0 uses a zero cache-write delay. With the default 100 ms delay the test saw only 5,390 callbacks and rejected the run."
        : "Measured from sending the boxed TL bytes over a pipe to confirming each batch. This excludes encryption, session storage and the library’s own event handler. Replay runs used staggered, overlapping processes. Encrypted clients ran one at a time.",
      table(
        [
          "Client",
          "Profile",
          "Median burst (ms)",
          "Worst burst (ms)",
          "CPU (%)",
          "RSS start (MiB)",
          "Peak (MiB)",
          "End (MiB)",
        ],
        Object.entries(runs[task]).flatMap(([id, profiles]) =>
          profiles.map((r, i) => [
            clientName(id, task),
            i ? "Pause" : "Fast",
            r.median,
            r.worst,
            r.meanCpu,
            r.initial,
            r.peak,
            r.final,
          ]),
        ),
      ),
    );
  }
  sections.push(
    "## History",
    "Milliseconds to receive a 50-message page, p95 per phase of the encrypted comparison.",
    table(
      ["Client", "Profile", "Before", "300/s", "2,000/s", "Bursts", "After"],
      Object.entries(runs.delivery).flatMap(([id, profiles]) =>
        profiles.map((r, i) => [
          clientName(id, "delivery"),
          i ? "Pause" : "Fast",
          ...r.historyTail,
        ]),
      ),
    ),
    "## Sessions",
    "Median of eleven operations in microseconds on 100 or 10,000 saved peers. Cold SQLite includes key derivation.",
    table(
      ["Operation", ...Object.values(stores).map(([name]) => name)],
      sessionViews.map((row) => {
        const values: (string | number)[] = [row.title];
        for (const key of Object.keys(stores)) {
          values.push(row.values[key]);
        }
        return values;
      }),
    ),
    "## Live",
    "On " +
      live.date +
      " UTC the first configuration request to DC " +
      live.dc +
      " took " +
      live.first +
      " ms including transport key setup. Subsequent requests shared the connection and waited 1.5 seconds between calls. No account signed in.",
    table(
      ["Pair", "help.getNearestDc() (ms)", "help.getConfig() (ms)"],
      live.nearest.map((value, i) => [i + 1, value, live.config[i]]),
    ),
    "## Requests",
    "Each client called updates.getState() and checked the response over a warm connection. Times are medians of six run averages. The last two columns use sixteen callers on one socket. A dash means the grammers sender could only run one caller.",
  );
  for (const [label, data] of [
    ["Local", network.local],
    ["50 ms round trip", network.delayed],
  ] as const) {
    sections.push(
      "### " + label,
      compare([
        ["Calls/s", data.calls1],
        ["Time (ms)", data.time1],
        ["CPU (µs/call)", data.cpu1],
        ["Calls/s (16 callers)", data.calls16],
        ["CPU (µs/call, 16 callers)", data.cpu16],
      ]),
    );
  }
  sections.push(
    "## Transfers",
    "We checked 512 KiB parts over one warm connection. The relay added 25 ms in each direction without a bandwidth limit. Each cell represents the median of six runs. CPU cost counts only the client. The timer excludes disk writes and login.",
  );
  for (const [label, data, width] of [
    ["Local", network.local, 1],
    ["50 ms round trip", network.delayed, 1],
    ["50 ms round trip with four requests in flight", network.delayed, 4],
  ] as const) {
    const values: Record<string, Record<string, number>> = data;
    sections.push(
      "### " + label,
      compare([
        ["Download (MiB/s)", values["download" + width]],
        ["CPU (s/GiB down)", values["cpudownload" + width]],
        ["Upload (MiB/s)", values["upload" + width]],
        ["CPU (s/GiB up)", values["cpuupload" + width]],
      ]),
    );
  }
  sections.push(
    "## Startup",
    "Each run imported the library and serialized help.getConfig() in a fresh interpreter. Peak memory includes Python. The timer excludes interpreter startup. Both columns show the median of eleven runs.",
    compare([
      ["Time (ms)", startup[0].values],
      ["Peak RSS (MiB)", startup[1].values],
    ]),
    "## Codecs",
    "All eleven clients produced the same bytes. Each figure is the median of eleven process averages. Timings exclude transport and encryption. File payloads are 512 KiB each.",
    compare(codecs.map((view) => [view.title + " (" + view.unit + ")", view.values])),
  );
  sections.push(
    "## Setup",
    "In a miniproto 0.3.0 checkout, run `uv run poe bench-clients setup --python-only`, then `uv run poe bench-clients smoke --python-only` and `uv run poe bench-clients events`. The ZIP includes standalone instructions. Client packages stay in isolated environments. Only the opt-in live task calls Telegram.",
  );
  return sections.join("\n\n");
}
