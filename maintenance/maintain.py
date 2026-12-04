import json, subprocess, sys, shutil
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
def main():
    config = json.loads((ROOT / "maintenance/config.json").read_text(encoding="utf-8"))
    results = []
    for command in config["checks"]:
        command = [sys.executable if x == "$python" else x for x in command]
        if not shutil.which(command[0]):
            results.append({"command": command, "status": "skipped", "reason": "missing executable"})
            continue
        try:
            p = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, errors="replace", timeout=120)
            results.append({"command": command, "status": "passed" if p.returncode == 0 else "failed", "exit_code": p.returncode})
        except (OSError, subprocess.TimeoutExpired) as exc:
            results.append({"command": command, "status": "failed", "reason": type(exc).__name__})
    report = {"timestamp": datetime.now(timezone.utc).isoformat(), "checks": results}
    target = ROOT / "maintenance-report.json"
    target.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return int(any(r["status"] != "passed" for r in results))
if __name__ == "__main__":
    sys.exit(main())
