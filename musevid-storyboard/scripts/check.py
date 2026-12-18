"""Check the structure and timing of a MuseVid storyboard."""
import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, strings, times, label):
    require(isinstance(obj, dict), f"{label} must be an object")
    for key in strings:
        value = obj.get(key)
        require(isinstance(value, str) and value.strip(), f"{label}: missing text for {key}")
    for key in times:
        value = obj.get(key)
        require(type(value) is int and value >= 0, f"{label}: invalid {key}")


def check(plan):
    fields(plan, ("title", "aspectRatio"), ("sourceStartMs", "durationMs"), "plan")
    shots = plan.get("shots")
    require(isinstance(shots, list) and shots, "Expected a nonempty shots array")
    seen = set()
    cursor = 0
    for index, shot in enumerate(shots, 1):
        label = f"Shot {index}"
        fields(shot, ("id", "cue", "still", "motion"), ("startMs", "endMs"), label)
        key = shot["id"].strip()
        require(key not in seen, f"{label}: duplicate id {key}")
        seen.add(key)
        require(type(shot.get("lipSync")) is bool, f"{label}: expected boolean lipSync")
        require(shot["startMs"] == cursor, f"{label}: expected start at {cursor} ms")
        require(shot["endMs"] > cursor, f"{label}: duration must be positive")
        cursor = shot["endMs"]
    require(cursor == plan["durationMs"], f"Last cut at {cursor} ms disagrees with durationMs")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py plan.json")
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        check(data)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    print(f"OK: {len(data['shots'])} shots, {data['durationMs']} ms")
