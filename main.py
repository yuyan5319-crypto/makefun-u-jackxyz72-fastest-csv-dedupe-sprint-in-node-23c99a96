#!/usr/bin/env python3
"""Write the Node CSV dedupe program (the judged entry text) to entry.txt."""
import os

ENTRY = r'''// main.mjs - fastest CSV dedupe: header once, exact duplicate
// data rows dropped, first occurrence kept, order preserved.
import { readFileSync, writeFileSync, readdirSync } from "node:fs";

// id from argv, else the sole /input/<id>.in file
const id = process.argv[2] ??
  readdirSync("/input").find(f => f.endsWith(".in"))?.slice(0, -3);
if (!id) process.exit(1);

const lines = readFileSync(`/input/${id}.in`, "utf8").split("\n");
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line
if (!lines.length) { writeFileSync(`/output/${id}.out`, ""); process.exit(0); }

const seen = new Set();
const out = [lines[0]]; // header, unchanged, exactly once
for (let i = 1; i < lines.length; i++) {
  const row = lines[i];
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}
writeFileSync(`/output/${id}.out`, out.join("\n") + "\n");
'''


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    # Gate self-check: 1..1000 chars, not only whitespace, and the
    # program really carries the Set-based whole-line dedupe.
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    assert "new Set()" in text and "seen.has(row)" in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
