"""Entry writer for the Fastest CSV Dedupe Sprint in Node bounty.

The judged text is the Node program below (main.mjs). This script
places it at /output/entry.txt as UTF-8, inside the 1-to-1000
character gate, with mode 0644 so the grader can read it.
"""

import os
from pathlib import Path

PROGRAM = r'''// main.mjs — dedupe a CSV: header once, first copy of every row kept.
import { readFileSync, writeFileSync, readdirSync, mkdirSync } from "node:fs";

// Which file: the id argument, else the .in file waiting in /input.
const id = process.argv[2] ??
  readdirSync("/input").find((name) => name.endsWith(".in"))?.slice(0, -3);

const rows = readFileSync(`/input/${id}.in`, "utf8").split("\n");
if (rows[rows.length - 1] === "") rows.pop(); // ignore one trailing blank

const kept = []; // output lines, in original order
const seen = new Set(); // data lines already kept
for (let i = 0; i < rows.length; i++) {
  const line = rows[i].endsWith("\r") ? rows[i].slice(0, -1) : rows[i];
  if (i === 0) { kept.push(line); continue; } // header: once, unchanged
  if (!seen.has(line)) { seen.add(line); kept.push(line); } // first copy wins
}

mkdirSync("/output", { recursive: true });
writeFileSync(`/output/${id}.out`, kept.length ? kept.join("\n") + "\n" : "");
'''


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PROGRAM, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
