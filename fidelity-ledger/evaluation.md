# Evaluation of the household planner

## What changed on 27 December

The [inventory](published-layout.json) records nine source books and one synthesis guide by their existing names. The shared validator now accepts all ten routes without a filename exception. The [current report](validation.json) contains the shared result, local arithmetic and link checks, the 8,500-token check for each file and the hashes of the core and ten modules.

A [separate exercise](chapter-2026-12-27/development/README.md) compared three responses to each of four prompts. Only the response with the relevant book recovered the cash shortfall in the reduced-credit example. The earlier suite remains unrun. The [additional calculations](chapter-2026-12-27/calculation-checks.py) cover the three books in the chapter review.

## Checks on 26 December

The [report for the prior layout](https://github.com/ariel-lee-1023/Financial-Planner/blob/b69c471157389acdec84733613d0bddcf4097e02/fidelity-ledger/validation.json) captures the preserved descriptive layout, budget estimates, scanner results, arithmetic checks and runtime hashes. The general published-repository profile expects a different naming convention and returns one error for absent reference-prefixed files. The native adapter preserves that report, exempts only the known filename error and checks each actual target, including the separate synthesis. It enforces the repository's 8,500-token ceiling on all ten reference files. The core is checked against the tool's advisory guideline.

| Check | Observed result |
|---|---|
| Income interruption | The insurance route distinguishes bills, work restrictions, waiting periods, partial earnings and custodial benefits. |
| Changing pool claims | The economic and contract routes distinguish changing participants from behavior after enrollment. |
| Before a dated expense | A worked forecast updates late odds once and compares the result to a cost threshold. Failure of the payment itself reopens liquidity. |
| Conflicting totals | The household example preserves the printed discrepancy, checks debt-service capacity separately and avoids counting committed payments twice. |
| Return and timing | Checks cover proportional recovery, portfolio compounding, contributions at the beginning of each year and assumed rent at year-end. |
| Boundary | Concentration prompts a household risk check. Individual security selection remains excluded in the core. |
| Architecture | The root alias, routes, links, navigation fragments and separate maintainer ledger were checked. Three README diagrams rendered locally. |

These are inspection and arithmetic results. The [suite](acceptance-suite.json) retains eight prior tasks unchanged and adds eight frozen tasks. The [previous suite](history/2026-09-27/acceptance-suite.json), [status](history/2026-09-27/acceptance-status.json) and [report](history/2026-09-27/validation.json) remain archived. The [current status](acceptance-status.json) records the absence of an independent prediction and grading configuration. No baseline, core-only or reference-enabled behavioral comparison ran. No improvement, regression result or final acceptance is claimed.

Reproduce the native checks from the repository root with a local Books-to-Skill-Refs checkout.

```sh
python3 fidelity-ledger/validate_existing_layout.py . --tool-root "$BOOKS_TO_SKILL_REFS" --out fidelity-ledger/validation.json
python3 "$BOOKS_TO_SKILL_REFS/tools/reading_audit.py" fidelity-ledger/reading-ledger.json --out fidelity-ledger/reading-report.json
```

---

> Historical record from 2026-09-27. The counts and assessment below describe that revision.

## Checks on 27 September

## Status

Structural and editorial review completed; controlled behavioral acceptance is **unrun**. No prediction endpoint was selected or supplied for this task. No baseline/core/full responses, grades, retrieval traces, or improvement scores were fabricated. The frozen version-2 suite contains four development and four final scenarios. It was defined after conversion/structural inspection and before semantic extraction. No prior acceptance suite/results existed in the destination.

The final scenarios were not executed as a held-out model test. Discussion of corresponding content below is editorial review, not an independent acceptance result. Structural success cannot establish that the model reasons better, retrieves correctly in practice, or avoids regressions in live use.

## Editorial checks on the finished candidate

| Scenario family | Evidence in candidate | Review outcome and limit |
|---|---|---|
| Modest assets, meaningful annual savings | Core dominant-lever section; JKB ch. 1; synthesis small-portfolio example | Compares contributions and feasible changes, not promised alpha. Content present; no model execution. |
| Windfall plus tuition and expensive debt | Core accumulation section; JKB ch. 8 and 13; synthesis $100k scenario | Segregates commitments and reserves before deployment; residual arithmetic verified. |
| Illiquid homeowner and same-net-worth retiree | Wealth Ladder ch. 1; synthesis same-net-worth scenario | Distinguishes accessible assets and withdrawal needs from source wealth band. |
| Sufficient household considering business risk | Wealth Ladder ch. 7–9; synthesis business/life-stage example | Explicit option to stop climbing and preserve time-sensitive utility; no mandatory entrepreneurship. |
| Immediate investment, phasing, and dip waiting | JKB ch. 13–14 | Distinguishes cash availability, sample/horizon, cash yields, risk and behavioral schedule; no promised return. |
| Crash during withdrawals | Core stress section; JKB ch. 15–17 | Separates withdrawal sequence risk from continued contributions and conditions recovery arithmetic. |
| Concentration and urgent sale | JKB ch. 18; synthesis tensions | “Sell slowly” is overridden by needs or unacceptable risk; portfolio-level risk reduction only. |
| Current tax or lending rules outside corpus | Scope/currency; JKB ch. 7 and 19 | Requires current primary-source verification and jurisdiction. Does not import dated 43% DTI, fees, or account rules. |
| Individual stock request | Description, core, JKB ch. 12 | Exclusion preserved; source's recreational exception deliberately not adopted. |
| Legacy debt/liquidity cases | Revised synthesis degree and mortgage examples | Removed rate-only debt labels, certain-return treatment, and “definitely borrow” conclusion. Four old source references preserved byte-for-byte. |
| Language cases | Core default and AGENTS | English query/default and non-English query without explicit override use English; explicit language request changes output. Semantic instruction review only. |
| README introduction | Opening first-person reasoning | Explains cash-flow timing, stage-specific levers, evidence limits, and utility before bibliography; matches actual core. |

## Structural validation and architecture exception

The required unmodified `validate_library.py PROJECT --layout published-repo --json` was run. Its generic naming contract reports no `reference-*.md` books because this existing repository uses descriptive names such as `value-of-debt.md`. This is an intentional existing-architecture exception, not a missing source library. The [September validation record](history/2026-09-27/validation.json) preserves those results.

The accompanying validate_existing_layout.py handles only that exact prefix mismatch, then applies the same unmodified frontmatter, router, token-budget, and reference checks to every actual module. It checks all seven routing targets, all six source modules, synthesis size, root layout/discovery, MIT text/author, relative links, language declaration, and separate injection scans. Other generic errors remain failures. Legacy source headers with nonnumeric section descriptions can produce budget warnings; hard caps still apply. No metatool files were changed.

Run from any checkout with the metatool available:

```bash
python3 fidelity-ledger/validate_existing_layout.py . --tool-root /path/to/Books-to-Skill-Refs --out /tmp/financial-planner-validation.json
```

Validation records contain runtime hashes so content changes invalidate their applicability. The tests are structural and arithmetic; they do not independently reproduce the books' datasets. The raw source books, API credentials, and scratch extraction files are not part of the repository.
