"""Run reproducible end-to-end checks and fill the supplied validation template."""
import csv
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
DATA = ROOT / "data"
OUT.mkdir(exist_ok=True)
logs = []
results = {}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def execute(label, source, target):
    command = [sys.executable, str(ROOT / "sensor_monitor.py"), str(source), str(target)]
    run = subprocess.run(command, capture_output=True, text=True)
    message = (run.stdout + run.stderr).strip()
    logs.append(f"[{label}] {source.name} -> {target.name}\nExit: {run.returncode}\n{message}")
    return run.returncode, message


def record(test_id, expected, observed, ok, evidence):
    results[test_id] = dict(expected=expected, observed=observed,
                            pass_fail="PASS" if ok else "FAIL", evidence=evidence)
    logs.append(f"[{test_id} summary] {results[test_id]['pass_fail']}: {observed}")


source_rows = read_csv(DATA / "practice-data.csv")
code, message = execute("T01 CSV", DATA / "practice-data.csv", OUT / "output.csv")
mock_code, mock_message = execute("T01 JSON", DATA / "mock-input.json", OUT / "mock-output.csv")
units = {"temperature": "°C", "voltage": "V", "current": "A"}
expected_rows = []
for row in source_rows:
    value, threshold = float(row["value"]), float(row["threshold"])
    expected_rows.append({**row, "unit": units[row["sensor"]],
                          "threshold_result": "ABOVE" if value > threshold else "BELOW" if value < threshold else "AT_THRESHOLD"})
actual = read_csv(OUT / "output.csv") if code == 0 else []
mock = read_csv(OUT / "mock-output.csv") if mock_code == 0 else []
ok = code == mock_code == 0 and len(source_rows) == 24 and expected_rows == actual == mock
counts = dict(Counter(row["threshold_result"] for row in actual))
record("T01", "24 CSV and JSON rows accepted; all original fields, units and comparisons correct",
       f"CSV exit={code}; JSON exit={mock_code}; CSV rows={len(actual)}; JSON rows={len(mock)}; expected match={ok}; {counts}",
       ok, "test-log.txt [T01 CSV, T01 JSON]; output.csv; mock-output.csv")

with tempfile.TemporaryDirectory() as temp:
    tmp = Path(temp)
    empty = tmp / "empty.csv"
    empty.write_text(",".join(source_rows[0]) + "\n", encoding="utf-8")
    observations = []
    checks = []
    for label, path in [("empty", empty), ("missing", tmp / "missing.csv")]:
        dest = tmp / (label + "-output.csv")
        code, msg = execute("T02 " + label, path, dest)
        correct_message = "empty input" in msg if label == "empty" else "No such file" in msg
        checks.append(code == 1 and correct_message and not dest.exists())
        observations.append(f"{label}: exit={code}, output exists={dest.exists()}, {msg}")
    record("T02", "Empty input and missing file rejected; no new output created",
           "; ".join(observations), all(checks), "test-log.txt [T02 empty, T02 missing]")

    observations, checks = [], []
    cases = [
        ("unsupported-sensor", {"sensor": "humidity"}, "unsupported sensor"),
        ("missing-value", {"value": None}, "value is missing or empty"),
        ("invalid-number", {"value": "abc"}, "value must be a finite number"),
        ("invalid-timestamp", {"timestamp": "not-a-date"}, "timestamp must be ISO"),
        ("invalid-status", {"status": "unknown"}, "unsupported status"),
        ("nonfinite", {"threshold": "NaN"}, "threshold must be a finite number"),
    ]
    for label, changes, expected_error in cases:
        path = tmp / (label + ".json")
        path.write_text(json.dumps([{**source_rows[0], **changes}]), encoding="utf-8")
        dest = tmp / (label + "-output.csv")
        code, msg = execute("T03 " + label, path, dest)
        checks.append(code == 1 and expected_error in msg and not dest.exists())
        observations.append(f"{label}: exit={code}, output exists={dest.exists()}, {msg}")
    record("T03", "All six synthetic constraint violations rejected with relevant errors and no new output",
           "; ".join(observations), all(checks), "test-log.txt [T03 cases]")

    boundary = tmp / "equal.json"
    boundary.write_text(json.dumps([{**source_rows[0], "value": source_rows[0]["threshold"]}]), encoding="utf-8")
    dest = tmp / "equal-output.csv"
    code, msg = execute("T04 equal threshold", boundary, dest)
    observed = read_csv(dest)[0]["threshold_result"] if code == 0 else msg
    record("T04", "Equal reading produces AT_THRESHOLD", f"exit={code}; result={observed}",
           code == 0 and observed == "AT_THRESHOLD", "test-log.txt [T04 equal threshold]")

template = read_csv(DATA / "validation-template.csv")
template.append({"test_id": "T04", "test_case": "Threshold equality"})
with (OUT / "validation-results.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    writer.writeheader()
    for row in template:
        writer.writerow({**row, **results[row["test_id"]]})

passed = sum(r["pass_fail"] == "PASS" for r in results.values())
summary = f"{passed}/{len(results)} validation groups passed."
(OUT / "test-log.txt").write_text(f"Python {sys.version.split()[0]}\nSynthetic data; executed validation\n\n" +
                                  "\n\n".join(logs) + "\n\n" + summary + "\n", encoding="utf-8")
print(summary)
print(counts)
raise SystemExit(0 if passed == len(results) else 1)
