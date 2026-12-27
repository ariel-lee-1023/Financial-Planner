# Three sources on household decisions

This review compares the working references at `b69c471157389acdec84733613d0bddcf4097e02` with the editions identified in the [reading ledger](reading-ledger.json). Each title opens a table of decisions with locations in the original and the corresponding heading in the revised reference.

The local ceiling is 8,500 estimated tokens per complete reference. All three stay within it. The [arithmetic checks](calculation-checks.py) recompute the retained numerical examples from stated inputs. Run them with Python 3 and assertions enabled.

| Work | Units | Earlier body / file | Revised body / file | File comparison band | Position |
| --- | ---: | ---: | ---: | ---: | --- |
| [Thomas Sowell — Basic Economics (4th ed., 2011)](basic-economics.md) | 34 | 4,140 / 4,391 | 7,930 / 8,252 | 9,854–12,043 | below |
| [Richard A. Brealey, Stewart C. Myers, Franklin Allen and Alex Edmans — Principles of Corporate Finance (14th ed., 2023)](corporate-finance.md) | 87 | 6,693 / 6,982 | 8,020 / 8,318 | 14,809–18,100 | below |
| [Eric Rasmusen — Games and Information (third-edition working text, 2000)](games-and-information.md) | 42 | 4,800 / 5,101 | 8,097 / 8,420 | 10,977–13,416 | below |

The counts use the Books-to-Skill-Refs token estimator. Body counts omit headings, the leading source record and table separator lines. The file count includes them. Each comparison band is the study estimate for the recorded number and type of sections, plus or minus ten percent. Body allocations were set separately to reflect the work a reader needs from the source.

## What was checked

The [decision file](chapters.json) records 163 decisions covering chapters and separately identifiable material such as introductions, cases, entries, reviews or appendices. The totals include 83 expanded, 14 corrected, 9 retained, 35 compressed and 22 excluded. A decision is a unit of editorial review. It may cover a short entry or a substantial chapter.

The [reading report](reading-report.json) summarizes 726 bounded inspections. They establish the evidence used for the recorded decisions. No claim of line-by-line reading follows from a chapter count. Line numbers, pages and estimates for images have different bases. Use the individual source record for the coordinate system. Selection digests were checked against the local texts and rendered evidence where recorded. The raw sources remain outside this repository.

| Source key | Distinct units of input | Repeated units | Estimated input tokens | Fourfold input alert |
| --- | ---: | ---: | ---: | --- |
| 10 | 379 | 8 | 61,723 | reviewed |
| 11p | 4424 | 1027 | 90,465 | reviewed |
| 14 | 4958 | 2075 | 76,201 | reviewed |
| 11 | 20 | 0 | 316 | — |

The alert compares recorded input with four times the planned output allowance for each source. Repeated lines include overlap where a conclusion depends on context. Page and text records can describe the same passage.

Textbook exercises, chapter reviews, appendices and cases often restate an earlier claim with a changed denominator, information set or payment date. Reopening the original examples also allows the calculations to be checked.

The [package check](published-check.json) covers structure and routing. It cannot establish how well a reader will use the revised material.

## Development review

[Can the firm keep both promises?](development/README.md) compares the same questions under three conditions.
