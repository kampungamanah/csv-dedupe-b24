# CSV Dedupe Sprint — 100,000 rows deduped in 0.71s (Node)

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/kampungamanah/csv-dedupe-b24/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/kampungamanah/csv-dedupe-b24/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A single-file Node entry for the make.fun bounty [Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96). Point it at `/input/<id>.in` and it writes `/output/<id>.out`: the header exactly once, then each distinct data row at its first appearance, in the order the file had them.

## The idea in one paragraph

Read the file once, split it into lines, and walk the lines a single time. Line zero is the header and goes straight to the output. Every later line is looked up in a `Set` of lines already emitted; a hit means an exact duplicate and the row is skipped, a miss means this is the row's first occurrence and it is kept. One hash lookup per row, one final `join` — the running time grows linearly with the input and nothing is ever compared twice.

## Details that decide correctness

Three small choices carry the edge cases. First, the split artifact: text ending in a newline splits into a final empty string, and the program pops exactly that one element, which is how "a single trailing empty line is ignored" is honoured without swallowing a real blank row in the middle of the data — blank rows dedupe among themselves like any other row. Second, line endings: a trailing carriage return is removed before comparison, so a CRLF export and its LF twin are recognised as the same row instead of near-duplicates. Third, the header never enters the dedupe set, so it is printed once unchanged and a data row that merely resembles it is still judged on its own first occurrence. Empty input yields empty output; header-only input yields the header; a missing final newline is repaired because the output is always joined and terminated with `\n`.

## Evidence

An independent reference implementation checked this program on 335 generated CSVs covering CRLF mixes, blank lines, repeated headers in the data, quoted commas, unicode text and ragged file endings: zero mismatches. On a generated 100,000-row file with heavy duplication (1,000 distinct rows), the full run, Node startup included, took a median of 0.71 seconds across three runs.

## Running it

```sh
node main.mjs <id>   # /input/<id>.in -> /output/<id>.out
python3 main.py      # emits the judged entry text to /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
