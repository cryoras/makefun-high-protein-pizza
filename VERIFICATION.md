# Local verification

Built on 2026-12-01 from the downloaded kit. `RULES.txt` and `competition.yaml` were read fully before the candidates were written. No older entry repositories were read. No dependencies were installed, network operations performed, credentials read, submissions made or pushes attempted.

## Final program: independent runs

```sh
OUTPUT_PATH=/tmp/entry-a.txt python3 main.py
OUTPUT_PATH=/tmp/entry-b.txt python3 main.py
sha256sum /tmp/entry-a.txt /tmp/entry-b.txt
wc -c /tmp/entry-a.txt /tmp/entry-b.txt
cmp /tmp/entry-a.txt /tmp/entry-b.txt
```

Actual results:

```text
bf6cd1dd7c2c70d41be67201cbb238350c0ab4120f053ecff5132a861163792f  /tmp/entry-a.txt
bf6cd1dd7c2c70d41be67201cbb238350c0ab4120f053ecff5132a861163792f  /tmp/entry-b.txt
367 /tmp/entry-a.txt
367 /tmp/entry-b.txt
734 total
cmp: exit 0 (byte-identical)
Python len(decoded text): 367
```

Both files decode strictly as UTF-8, match the `ENTRY` string constant, contain one nonblank line and contain no CR or LF, including at the end. All 367 characters are ASCII and therefore also occupy 367 UTF-8 bytes.

## Validation and content checks

- Empty and 601-character substituted constants each raised `ValueError` and exited nonzero before writing a file.
- Multiline and whitespace-only substituted constants also raised `ValueError` and exited nonzero before writing.
- All 16 candidate pitches are distinct and between 1 and 600 characters (actual range: 327-367); all have five scores.
- Candidate 1 and the README quotation match the final `ENTRY` verbatim.
- The winner's ingredients total 1,000g and its counted protein totals 170.5g under the stated assumptions; the pitch claims around 160g.
- Recipe plausibility was reviewed on paper; no physical bake or judge-model evaluation was performed.

## Default output path

SKIPPED: /output does not exist or is not writable; no default-path write attempted.

`main.py` still defaults to `/output/entry.txt`; `OUTPUT_PATH` was used for both local runs.
