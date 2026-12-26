import { labels } from "./clients.ts";
import data from "./load.json";

export type Scenario = keyof typeof data;
type Point = number | null;
export type Run = {
  cpu: number[];
  rss: number[];
  p95: Point[];
  pending: number[];
  history: Point[];
  median: number;
  worst: number;
  meanCpu: number;
  peak: number;
  initial: number;
  final: number;
  bursts: number[];
  historyTail: number[];
};
export const runs: Record<Scenario, Record<string, Run[]>> = data;
export const metrics = {
  cpu: {
    name: "CPU",
    units: "%",
    label: "Client CPU · 100% is one busy core",
    text: "One point covers one second of process time. Long waits can hold up the next message even when the CPU has time to spare.",
  },
  rss: {
    name: "Memory",
    units: " MiB",
    label: "Resident memory · MiB",
    text: "Look at the quiet stretches on either side of the traffic. A runtime may keep previously allocated pages for the next burst.",
  },
  p95: {
    name: "Delivery",
    units: " ms",
    label: "Delivery time · p95 in ms",
    text: "For messages sent during the selected second, 95% reached the measurement point within this time. Gaps mean no new arrivals.",
  },
  pending: {
    name: "Backlog",
    units: "",
    label: "Peak outstanding messages in each second",
    text: "This includes messages in transit. Each burst puts 2,000 messages in flight. Switch to Delivery to see how long they waited.",
  },
  history: {
    name: "History",
    units: " ms",
    label: "Slowest 50-message page in each second · ms",
    text: "The workload includes four history pages per second. A spike shows when incoming traffic held up the history reader.",
  },
};
export type Metric = keyof typeof metrics;
export const phases = [
  { name: "Quiet", start: 0 },
  { name: "300/s", start: 10 },
  { name: "2,000/s", start: 40 },
  { name: "Bursts", start: 70 },
  { name: "Quiet", start: 100 },
];
export function label(id: string, scenario: Scenario) {
  return labels[id][0] + (id === "pyroblack" && scenario === "delivery" ? " (tuned)" : "");
}
export function axis(key: Metric, pair: Run[]) {
  const max = Math.max(...pair.flatMap((run) => run[key].map((v) => v ?? 0)));
  const scale = 10 ** Math.floor(Math.log10(Math.max(0.01, max)));
  return ([1, 1.2, 1.6, 2, 2.4, 3.2, 4, 5, 6, 8, 10].find((n) => n * scale >= max) ?? 10) * scale;
}
export function plot(key: Metric, run: Run, scale: number) {
  const values = run[key];
  let path = "";
  let pen = false;
  for (const [i, value] of values.entries()) {
    if (value === null) {
      pen = false;
      continue;
    }
    const x = (i + 0.5) * 10;
    const y = +(250 * (1 - value / scale)).toFixed(2);
    path += (pen ? "L" : "M") + x + "," + y;
    if (!pen && values[i + 1] == null) {
      path += "l.15,0";
    }
    pen = true;
  }
  return path;
}
export function tick(key: Metric, sec: number, run: Run) {
  const value = run[key][sec];
  return value == null
    ? key === "history"
      ? "No reads"
      : "No arrivals"
    : value.toLocaleString("en-US", { maximumFractionDigits: 2 }) + metrics[key].units;
}
