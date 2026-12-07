# Changelog

## 0.4.1 – 2026-12-04

- Help page, opened with **help** in the header. It explains the search; what the scores mean, with a drawing of the idea behind the cosine; and the contrast view step by step: the noise, the noise floor (median), the spread (MAD), the height above the noise z, and why the threshold is 3, with a worked example and a screenshot of a real search. It also covers the limits of the method, the search scope, the index, OCR, the review pages, requests from Obsidian and offline use.
- The contrast view links to that explanation ("How is this computed?"), shows the number of documents with a thousands separator and names the estimator actually used (MAD, or IQR as fallback).
- The name is written **see-also** wherever it is shown: header, page titles, help page, terminal messages, Obsidian plugin (1.0.1, now "Send to see-also"). File names such as `see_also.db` and the folder `~/see_also_ocr` are unchanged.
- Singular and plural on the status page ("1 file", "1 OCR version", "1 still needs OCR").
- Tests: the contrast test now really uses normally distributed scores (before, a mistake made all test scores identical).

## 0.4.0 – 2026-11-23

First public version. see-also has been in daily use on one Mac since mid-2026; this release collects that state.

- Semantic search over a PDF collection with `intfloat/multilingual-e5-large`, exact cosine search over all passages, per-document ranking, contrast view.
- Index in one SQLite file (`see_also.db`) with stable passage IDs; incremental updates of new, changed and deleted files; cancel at any time without damage.
- Isolated PDF reading: crashing or hanging PDFs are recorded as problem files, the run continues.
- OCR for scanned PDFs with ocrmypdf into a separate folder; originals are never changed. Review pages for damaged or unreadable files.
- Search scope by area; requests from Obsidian via a small plugin.
- Offline operation once the model is downloaded.
- English user interface, test suite with network access blocked, GitHub Actions on Linux and macOS.
