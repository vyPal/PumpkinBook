"""List new, changed and async v0.2 imports from a Pumpkin checkout."""
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

pumpkin = Path(sys.argv[1])
wit = pumpkin / "crates/pumpkin-plugin-wit/v0.2"
# Last book checkpoint before the host switch. Compare by interface and resource,
# since e.g. Player.set-health and BossBar.set-health have different signatures.
baseline = "6361843f5d9029b0cf7ecd6b1f2e86ace1256934"


def calls(source):
    resource = ""
    for line in re.sub(r"//[^\n]*", "", source).splitlines():
        if match := re.match(r"    resource %?([\w-]+) \{", line):
            resource = match[1]
        elif line.strip() == "}":
            resource = ""
        elif match := re.match(r"\s*%?([\w-]+):\s*(static )?(async )?func\s*(.*);", line):
            name, static, asynchronous, signature = match.groups()
            yield (resource, name), (bool(static), bool(asynchronous), signature)


lines = [
    "# Host calls in v0.2", "",
    "Use this index to check which host calls need `.await` and which signatures changed. "
    "It includes async functions and new or changed declarations since the previous book checkpoint. "
    "Unchanged synchronous calls are omitted. See the [event reference](./event-reference.md) "
    "for event records and [API versions](../api-versions.md) for GameTest limitations.", "",
    "The signatures use WIT types. Use the snake_case names in Rust. "
    "For an async string argument pass an owned `String`, for example "
    "`sender.has_permission(\"example:use\".into()).await`. "
    "A resource name above a table identifies the receiver. A static method takes no receiver.", "",
]
for file in sorted(wit.glob("*.wit")):
    if file.stem in {"event", "gametest", "plugin"}:
        continue
    before = subprocess.check_output(
        ["git", "-C", pumpkin, "show", f"{baseline}:crates/pumpkin-plugin-wit/v0.1/{file.name}"],
        text=True,
    )
    old = dict(calls(before))
    groups = defaultdict(list)
    for key, value in calls(file.read_text()):
        resource, name = key
        static, asynchronous, signature = value
        if not asynchronous and old.get(key) == value:
            continue
        label = "static " if static else ""
        call = name.replace("-", "_") + signature
        groups[resource].append(f"| `{label}{call}` | {'yes' if asynchronous else 'no'} |")
    if groups:
        lines.extend([f"## {file.stem.replace('-', ' ').title()}", ""])
    for resource, rows in groups.items():
        title = f"`{resource}` methods" if resource else "Free functions"
        lines.extend([f"| {title} | Await |", "|---|---|", *sorted(rows), ""])

page = Path(__file__).resolve().parents[1] / "src/advanced/host-calls.md"
page.write_text("\n".join(lines))
