"""Generate data for the charts from validated runs. Original samples stay in results/."""

import json
from bisect import bisect_right
from collections import defaultdict
from math import ceil
from pathlib import Path
from statistics import mean, median

root = Path(__file__).parent.resolve()
results = root / "results"
out = root / "charts"
versions = json.loads((root / "versions.json").read_text())


def load(name):
    return json.loads((results / name).read_text())


def check_versions():
    if not (results / "versions.json").exists():
        return
    stale = [
        f"{task} ({client})"
        for task, measured in load("versions.json").items()
        for client, version in measured.items()
        if versions.get(client) != version
    ]
    if stale:
        raise ValueError("Client versions changed. Rerun " + ", ".join(stale))


def write(name, data):
    (out / name).write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def p95(items):
    return sorted(items)[ceil(len(items) * 0.95) - 1]


def traffic(raw, encrypted):
    stats = raw["stats"]
    if encrypted:
        assert len(raw["received"]) == len(raw["sent"]) == 89000 and raw["connections"] == 1
        pushes = list(zip(raw["sent"], raw["received"], strict=True))
        history = raw["history"]
        width = 1
    else:
        assert raw["seconds"] == 120
        pushes = [(s, r) for s, r, t in zip(raw["sent"], raw["done"], raw["tags"], strict=True) if t > 0]
        history = [(s, r - s) for s, r, t in zip(raw["sent"], raw["done"], raw["tags"], strict=True) if t < 0]
        width = 10
    assert len(history) == 480 and len(pushes) * width == 89000 and len(stats) == 481
    start_times = [s for s, _ in pushes]
    end_times = [r for _, r in pushes]
    assert all(r >= s for s, r in pushes) and sorted(end_times) == end_times
    readings = {k: [] for k in ("cpu", "rss", "p95", "pending", "history")}
    for sec in range(120):
        start, end = stats[4 * sec], stats[4 * sec + 4]
        readings["cpu"].append(round(100 * (end[2] - start[2]) / (end[0] - start[0]), 2))
        readings["rss"].append(round(end[1], 2))
        first = bisect_right(start_times, sec)
        last = bisect_right(start_times, sec + 1)
        lags = [(end_times[i] - start_times[i]) * 1000 for i in range(first, last)]
        readings["p95"].append(round(p95(lags), 2) if lags else None)
        readings["pending"].append(
            width
            * max(
                [first - bisect_right(end_times, sec)]
                + [i + 1 - bisect_right(end_times, start_times[i]) for i in range(first, last)]
            )
        )
        reads = [t * 1000 for s, t in history if sec <= s < sec + 1]
        readings["history"].append(round(max(reads), 2) if reads else None)
    bursts = []
    for i in range(69000, 89000, 2000):
        first = i // width
        last = (i + 2000) // width - 1
        assert start_times[first] == start_times[last]
        bursts.append((end_times[last] - start_times[first]) * 1000)
    history_tail = [
        round(p95([t * 1000 for s, t in history if begin <= s < finish]), 3)
        for begin, finish in [(0, 10), (10, 40), (40, 70), (70, 100), (100, 120)]
    ]
    return dict(
        **readings,
        bursts=[round(t, 3) for t in bursts],
        median=round(median(bursts), 3),
        worst=round(max(bursts), 3),
        meanCpu=round(mean(readings["cpu"][40:70]), 2),
        peak=round(max(t[1] for t in stats), 2),
        initial=round(stats[0][1], 2),
        final=round(stats[-1][1], 2),
        historyTail=history_tail,
    )


def streams():
    clients = ("miniproto", "telethon", "kurigram", "pyroblack")
    delivered = {}
    for name in clients:
        key = "pyroblack-eager" if name == "pyroblack" else name
        delivered[name] = [traffic(load(f"events-{key}-{pause}-120.json"), True) for pause in [0, 2]]
    replay = {}
    digests = set()
    for name in versions:
        if name in ("python", "rust"):
            continue
        samples = [load(f"{name}-{pause}-120.json") for pause in [0, 2]]
        digests.update(v["sha256"] for v in samples)
        replay[name] = [traffic(v, False) for v in samples]
    assert len(digests) == 1
    write("load.json", {"delivery": delivered, "replay": replay})
    for key, group in [("delivery", delivered), ("replay", replay)]:
        print(key, "fast median (ms), paused median (ms), busy CPU (%), peak RSS (MiB)")
        for name, (a, b) in group.items():
            print(name, a["median"], b["median"], a["meanCpu"], a["peak"])


def network(filename):
    data = defaultdict(list)
    rows = [json.loads(line) for line in (results / filename).read_text().splitlines()]
    assert not rows[-1]["errors"]
    for row in rows:
        if "sample" in row:
            data[row["key"]].append(row)
    summary = defaultdict(dict)
    for key, runs in data.items():
        assert len(runs) == 6 and {r["sample"] for r in runs} == set(range(6))
        client, kind, width = key.replace("auragram_armv8", "auragram").split("_")

        def middle(field, runs=runs):
            return median(r[field] for r in runs)

        if kind == "state":
            summary["calls" + width][client] = round(middle("rpcs_s"))
            if width == "1":
                summary["time1"][client] = round(middle("us_per_rpc") / 1000, 3)
            summary["cpu" + width][client] = round(middle("cpu_us_per_rpc"), 1)
        else:
            summary[kind + width][client] = round(middle("MiB_s"), 2)
            summary["cpu" + kind + width][client] = round(middle("cpu_us_per_rpc") * 2048 / 1e6, 2)
    for width in ("1", "4"):
        downloads = summary.get("download" + width, {})
        uploads = summary.get("upload" + width, {})
        missing = downloads.keys() ^ uploads.keys()
        if missing:
            raise ValueError(f"{filename} lacks a matching transfer direction at width {width} for {sorted(missing)}")
    return summary


def storage():
    data = {}
    for peers in (100, 10000):
        report = load(f"storage-{peers}.json")
        for row in report["results"]:
            assert len(row["samples_ms"]) == 11
            key = row["name"] + "_" + row["cache_state"]
            label = row["backend"] + "_" + str(peers)
            data.setdefault(key, {})[label] = round(1000 * median(row["samples_ms"]), 3)
    write("storage.json", data)


def codecs():
    raw = load("multi-run.json")
    assert all(len(samples) == 11 for samples in raw.values())
    timings = {
        key: {lib: round(median(r[i] for r in samples), 3) for lib, samples in raw.items() if len(samples[0]) > i}
        for i, key in enumerate(["history", "upload", "hash", "cdn", "first_ms", "peak_mib"])
    }
    write("measurements.json", {"versions": versions, "rounds": 11, "medians": timings})


if __name__ == "__main__":
    check_versions()
    out.mkdir(exist_ok=True)
    streams()
    storage()
    codecs()
    write("network.json", {"local": network("network.jsonl"), "delayed": network("latency.jsonl")})
    if (results / "live.json").exists() and (results / "live.json").stat().st_size:
        live = load("live.json")
        assert len(live["nearest"]) == len(live["config"]) == 11
        write("live.json", {key: live[key] for key in ["date", "dc", "first", "nearest", "config"]})
