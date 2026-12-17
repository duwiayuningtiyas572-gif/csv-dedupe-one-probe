import os

ENTRY = '''import { readdirSync, readFileSync, writeFileSync } from "node:fs";
// One read, one scan, one Set, one write; no column parsing or sorting.
const name = readdirSync("/input").find((f) => f.endsWith(".in"));
const text = readFileSync(`/input/${name}`, "utf8");
const seen = new Set();
const kept = [];
let start = 0;
while (start < text.length) {
  let end = text.indexOf("\\n", start);
  if (end === -1) end = text.length;
  let row = text.slice(start, end);
  if (row.charCodeAt(row.length - 1) === 13) row = row.slice(0, -1); // CRLF -> LF
  // add() is the only lookup: size grows solely on a first sighting,
  // one hash probe per row, header included from line one.
  const before = seen.size;
  seen.add(row);
  if (seen.size !== before) kept.push(row);
  start = end + 1;
}
// Trailing newline ends the scan; inner blank rows are data.
writeFileSync(`/output/${name.slice(0, -3)}.out`, kept.length ? kept.join("\\n") + "\\n" : "");
'''

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
