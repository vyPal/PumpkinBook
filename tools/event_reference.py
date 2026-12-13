"""Regenerate the event tables from a Pumpkin checkout passed as the first argument."""
import re
import sys
from collections import defaultdict
from pathlib import Path

crates = Path(sys.argv[1]) / "crates"
wit = (crates / "pumpkin-plugin-wit/v0.2/event.wit").read_text()
kinds = (crates / "pumpkin-plugin-api/src/events/kinds.rs").read_text()
bridge = (crates / "pumpkin-wasm-host/src/context.rs").read_text()
host_names = dict(re.findall(r"EventType::(\w+) => [\s{]*(\w+)::get_name_static", bridge))
groups = {}
created = set()
for file in crates.glob("pumpkin*/src/**/*.rs"):
    if "plugin/api/events/" in file.as_posix():
        source = file.read_text()
        for name in re.findall(r"struct (\w+)\b", source):
            groups[name] = file.parent.name
        # Some event types construct themselves from a helper, e.g. ChunkSend.filter.
        for name, body in re.findall(r"^impl (\w+) \{(.*?)^\}", source, re.M | re.S):
            if "Self::new(" in body:
                created.add(name)
    elif "wasm-host" not in file.as_posix() and "plugin-api" not in file.as_posix():
        source = re.sub(r"//[^\n]*", "", file.read_text())
        created.update(re.findall(r"\b(\w+)(?:::(?:new\w*|default)\s*\(|\s*\{)", source))

records = dict(re.findall(r"record ([\w-]+-event)\s*\{([^}]*)\}", wit))
rows = defaultdict(list)
for name, kind, getter in re.findall(r"(\w+) => (\w+), (get_\w+),", kinds):
    record = getter[4:].replace("_", "-") + "-event"
    host = host_names[kind]
    rows[groups.get(host, "other")].append((name, "cancelled:" in records.pop(record), host in created))
assert not records, records

page = Path(__file__).resolve().parents[1] / "src/advanced/event-reference.md"
events = sum(rows.values(), [])
lines = [
    "# Event reference", "",
    "Use these Rust record names with [EventHandler](../plugin-101/event-handlers.md). "
    "A **cancellable** record has a `cancelled` field. Write it back from a blocking handler. "
    "The action must also check that field for cancellation to take effect.", "",
    "**Fired** means the source scan found a constructor or struct literal for the corresponding "
    "server event at the [pinned revision](../introduction.md#source-commits-this-book-is-verified-against). "
    "This is a clue about coverage. Indirect construction can escape the scan, and a match alone "
    "cannot establish which game actions dispatch the event.", "",
    f"Of {len(events)} events, {sum(c for _, c, _ in events)} have a cancellation field "
    f"and {sum(f for _, _, f in events)} have a construction site.", "",
]
for group, items in sorted(rows.items()):
    lines.extend([f"## {group.title()} events", "", "| Event | Cancellable | Fired |", "|---|---|---|"])
    for name, cancel, fired in sorted(items):
        lines.append(f"| `{name}` | {'yes' if cancel else 'no'} | {'yes' if fired else '**no**'} |")
    lines.append("")
page.write_text("\n".join(lines))
