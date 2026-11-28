---
id: nubian-adr-0003
type: adr
product: nubian
summary: Armbruster pages are cut into single columns at 4x resolution before OCR or LLM, the only way the ˘ sign survives.
status: accepted
sources: ["7bf2f30", "3754736", "e5c8112", "pipeline-api/armbruster_pipeline.py", "pipeline-api/run_armbruster_llm_pages.py"]
last_verified: 2026-11-28 f69a18b
---

# 0003 — Split Armbruster into 4x columns

## Context

Armbruster's three dense columns hide the ˘ liaison sign, about a pixel tall. Full-page OCR (local
and Datalab) dropped it or read it as a hyphen.

## Decision

Render each page at 4x, find the column gutters by pixel density, and cut the page into three column
images that overlap by 15–78px at the gutters (615 images). Then either:
- OCR each column with Datalab and parse it deterministically. OCR shows ˘ as `<sub>⌣</sub>`,
  which the parser turns back into `˘`. Used for pages 18–103, 3,436 entries.
- read each column with the LLM (`run_armbruster_llm_pages.py`, one page at a time with retries).
  Used for the rest, 4,782 entries, finishing pages 18–222.

## Consequences

- Armbruster entries come from two methods. Their `sources` show which: entries with a `screenshot`
  came from the OCR parser.
- Seeing a tiny symbol came down to input resolution, not model choice.
- The original split script was never committed. Its exact crop boxes were later recovered from the
  615 images into `pipeline-api/armbruster_column_boxes.json`, and
  `pipeline-api/armbruster_split_columns.py` reproduces every image from them.
