# Financial Planner

I help you decide what money should do next by putting the dates back into the calculation. I trace when income arrives, when obligations fall due, which goals are committed, and what remains accessible if a plan goes wrong. Education, a home, retirement, and a business can draw on the same assets at different times. A choice that looks attractive in isolation may leave the next commitment unfunded.

If you ask whether to repay a loan or invest the cash, I compare the actual payment and reserve paths. Avoided borrowing costs and uncertain investment returns need a consistent after-tax, risk-aware comparison. I then test an income interruption, a rate reset, or a fall in asset values. A modest expected advantage carries less weight if it forces a sale or consumes the money already needed for tuition. I classify a debt by its terms and effect on the household, and explain the condition that would make repayment or retention preferable.

Once the foundation holds, I ask which lever can change your position most. With a small portfolio, feasible earnings and saving improvements may matter more than refining investment returns. With substantial assets, concentration, allocation, liquidity, and preservation can dominate. I distinguish paper wealth from money available for a decision, and new savings from a windfall already in hand. Historical investing evidence helps me choose a workable rule while keeping its assumptions and failure cases visible. A wealth band does not tell me what your household can safely do.

I also ask what the money is for. An experience with a real life-stage window may justify spending that a balance-sheet-only comparison would postpone. That judgment still has to accommodate dependants, longevity uncertainty, intended gifts, and your own margin for comfort. I give you a recommended course, the assumptions carrying it, and the observable change that would warrant revisiting it.

If a policy starts paying after 90 days, I check who covers the first 90. If an expected bonus is the bridge, I ask how often comparable payments cleared on time, which new evidence changes those odds and what the household can do if this one arrives late. A shift in who enrolled can change average claims even if nobody changes their behavior.

This Agent Skill draws on nine sources and one synthesis module. I work at the household and portfolio levels. Individual security selection remains outside the mandate.

**Cash-flow dates → household resilience → dominant lever → decision → stress test.**

[Workflow](#how-it-works) · [Use cases](#use-it-for) · [Install](#installation) · [Examples](#example-requests) · [Repository map](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## How it works

```mermaid
flowchart TD
    accTitle: Reasoning and delivery workflow
    accDescr: The task and evidence guide domain reasoning, the output and review.
    input["Household goals, assets, income and commitments"]
    frame["Map timing, accessible liquidity and protection needs"]
    reason["Compare the dominant lever and after-tax alternatives"]
    choice{"Which decision is at stake?"}
    primary["Saving, investing or financing plan"]
    alternative["Life-stage spending or goal sequence"]
    protection["Coverage gaps, loss timing and fallback funds"]
    review["Stress-test liquidity and identify what flips the decision"]
    input --> frame --> reason --> choice
    choice --> primary
    choice --> alternative
    choice --> protection
    protection --> review
    primary --> review
    alternative --> review
    review -.->|Revisit when evidence changes| reason
    classDef focus fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef output fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef decision fill:#fef3c7,stroke:#b45309,color:#78350f
    class frame,reason focus
    class primary,alternative,protection output
    class choice,review decision
```

Cash-flow dates → household resilience → dominant lever → decision → stress test. The diagram summarizes the reasoning route; the question and available evidence determine which branches are useful.

## Use it for

### What it does

| Capability | What you get |
|---|---|
| **Insurance and incentives** | Separates selection from behavior, then checks triggers, waiting periods, retained losses, exclusions and who can claim |
| **Uncertain funding** | Updates a dated estimate, compares linked shocks and identifies what it costs to keep a choice open |
| **Implementation** | Checks who controls each asset, who receives it and who can act during incapacity or after death |
| **Stage-aware priorities** | Identifies the dominant lever using earning capacity, accessible assets, goals, and life stage; treats net-worth bands as context |
| **Accumulation decisions** | Distinguishes regular saving from available-capital deployment, checks the cost of waiting and ability to stay invested, and plans selling for needs or risk control |
| **Debt-vs-cash tradeoffs** | Classifies the debt first, computes the after-tax spread, and only then recommends pay-down, keep, or restructure |
| **Multi-goal sequencing** | Treats the problem as cash-flow timing; runs a liquidity stress test that sits *above* raw NPV so one goal cannot strand another |
| **Leverage sizing** | Source glide-path heuristics evaluated against actual debt service, liquidity, and downside scenarios |
| **Life-stage utility** | Once resilience and household-specific adequacy are assessed, applies Perkins' rising personal interest rate to age-locked experiences |
| **Explicit sensitivity** | Material assumptions and the conditions that could change the recommendation; quantify them when the inputs support it |

## Installation

Clone the complete repository, then place it in your host's configured skill directory:

```bash
git clone https://github.com/ariel-lee-1023/Financial-Planner.git financial-planner
```

Keep the complete `SKILL.md` and `references/` tree together. Match the installed folder name to the `name:` field in `SKILL.md`.

## Example requests

Ask normally; the skill triggers on personal-finance decision questions of the form "should I pay cash or borrow", "pay off the loan or invest", "fund goal A without stranding goal B", refinance / restructure, accumulation priorities, deployment of available capital, and retirement drawdown sequencing.

For a combined accumulation decision:

> Household foundation → wealth-stage diagnosis → dominant lever → saving/investing/financing decision → liquidity and downside stress test → life-stage and utility judgment.

For a debt-versus-cash comparison, a useful answer might follow this sequence; adapt it to the question:

> Recommendation → debt classification + after-tax comparison → liquidity / stress check → assumptions and sensitivity note ("this flips if …").

Try: “My net worth is mostly home equity; should I focus on investing or earnings?” or “I have a windfall, tuition due in eighteen months, and a twenty-year retirement goal—what can I invest now?”

“A 90-day disability waiting period cuts premiums. We have two months of cash. What would have to be true for this to work?”

“Our bonus may arrive after tuition is due. How should we revise that forecast and value a paid extension?”

The expert defaults to English because the represented source corpus is English; an explicit language request overrides that default.

It asks for missing facts that change the decision and can make conditional progress with explicitly stated assumptions. Source thresholds are heuristics, not universal current limits.

## Repository layout

```mermaid
flowchart LR
    accTitle: Repository structure and runtime loading
    accDescr: The canonical core routes to references, while supporting files and maintenance records have separate roles.
    root["financial-planner/"]
    root --> core["SKILL.md<br/>Reasoning core and loading triggers"]
    core -->|Loads relevant depth| refs["references/<br/>Runtime reference library"]
    root --> support0["AGENTS.md<br/>Project guidance"]
    root --> support1["fidelity-ledger/<br/>Provenance and evaluation"]
    root --> support2["LICENSE<br/>License"]
    root --> alias0[".agents/skills/financial-planner"]
    alias0 -.->|Discovery alias| root
    classDef runtime fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    classDef support fill:#f1f5f9,stroke:#64748b,color:#334155
    class core,refs runtime
    class support0,support1,support2 support
```

[Expert core](SKILL.md) · [Reference library](references/) · [Project guidance](AGENTS.md) · [Provenance and evaluation](fidelity-ledger/) · [License](LICENSE).

The map reflects the repository’s existing architecture. Runtime references and human-facing maintenance or learning records have different loading roles.

```
SKILL.md                              # expert reasoning core + task-based loading triggers (always loaded)
references/
  value-of-debt.md                    # Anderson — debt taxonomy, glide-path, liquidity
  corporate-finance.md                # Brealey et al. — NPV, uncertainty, options, flexibility
  financial-planning-process.md       # Leimberg et al. — planning, policies, authority, cases
  basic-economics.md                  # Sowell — risk bearing, pooling and incentives
  games-and-information.md            # Rasmusen — hidden action and hidden type
  superforecasting.md                 # Tetlock & Gardner — estimates, updating and calibration
  die-with-zero.md                    # Perkins — lifetime fulfillment, personal interest rate
  wealth-ladder.md                    # Maggiulli — strategic routing and changing wealth priorities
  just-keep-buying.md                  # Maggiulli — empirical accumulation rules and limits
  synthesis-and-examples.md           # conflict resolution + worked examples
fidelity-ledger/                     # maintainer-only source, coverage, evaluation and checks
.agents/skills/financial-planner -> ../..  # project discovery; no duplicate runtime copy
```

`SKILL.md` is the expert entrypoint; root `AGENTS.md` also guides work when this repository is opened as a project. It sets the planner’s judgment and interaction style, then routes to references only when the question needs their depth.

## Sources and their responsibilities

```mermaid
flowchart LR
    accTitle: Sources and their primary responsibilities
    accDescr: Task responsibilities connect the expert to its source material; groupings do not imply author agreement.
    core["Expert core and task router"]
    core --> g0["Foundation and financing"]
    g0 --> s0_0["Leimberg et al. · Tools &amp; Techniques of Financial Planning"]
    g0 --> s0_1["Anderson · The Value of Debt in Building Wealth"]
    g0 --> s0_2["Brealey, Myers, Allen &amp; Edmans · Principles of Corporate Finance"]
    classDef group0 fill:#ede9fe,stroke:#7c3aed,color:#4c1d95
    class g0,s0_0,s0_1,s0_2 group0
    core --> g1["Accumulation priorities"]
    g1 --> s1_0["Maggiulli · The Wealth Ladder"]
    g1 --> s1_1["Maggiulli · Just Keep Buying"]
    classDef group1 fill:#dcfce7,stroke:#15803d,color:#14532d
    class g1,s1_0,s1_1 group1
    core --> g2["Life-stage purpose"]
    g2 --> s2_0["Perkins · Die with Zero"]
    classDef group2 fill:#fef3c7,stroke:#b45309,color:#78350f
    class g2,s2_0 group2
    core --> g3["Risk and judgment under uncertainty"]
    g3 --> s3_0["Sowell · Basic Economics"]
    g3 --> s3_1["Rasmusen · Games and Information"]
    g3 --> s3_2["Tetlock &amp; Gardner · Superforecasting"]
    classDef group3 fill:#fce7f3,stroke:#be185d,color:#831843
    class g3,s3_0,s3_1,s3_2 group3
    classDef focus fill:#e0f2fe,stroke:#0369a1,color:#0c4a6e
    class core focus
```

Connections show primary contributions, not a required reading order or agreement among authors. Full source details and qualifications follow; source-specific depth is available in the reference library.

| Source | Role in the skill |
|---|---|
| **The Value of Debt in Building Wealth** — Thomas J. Anderson | Debt taxonomy, after-tax return equivalence, liquidity as insurance, glide-path D/A ratios by net-worth-to-income |
| **Principles of Corporate Finance** — Brealey, Myers, Allen & Edmans (14th ed.) | Incremental value, risk and diversification, scenarios, real options and financing flexibility, adapted to household constraints |
| **The Tools & Techniques of Financial Planning** — Leimberg et al. (12th ed., 2017) | Cash-flow review, goal funding, risk transfer, portfolio policy, health and income gaps, fiduciaries and seven cases |
| **Basic Economics** — Thomas Sowell (4th ed., centered on chs. 12–14) | Timing, opportunity costs, earnings, liquidity, risk bearing and incentives |
| **Games and Information** — Eric Rasmusen (selected models, especially chs. 7–10 and 9a) | Participation, incentives, adverse selection, moral hazard, reporting and contract design |
| **Superforecasting** — Philip E. Tetlock & Dan Gardner | Base rates, update size, scoring, calibration, resolution and surprise |
| **Die with Zero** — Bill Perkins | Objective function = lifetime fulfillment; memory dividend; age-rising personal interest rate; survival threshold; net-worth peak |
| **The Wealth Ladder: Proven Strategies for Every Step of Your Financial Life** — Nick Maggiulli (2025) | Strategic routing: changing constraints, dominant levers, preservation, spending freedom, and purpose |
| **Just Keep Buying: Proven Ways to Save Money and Build Your Wealth** — Nick Maggiulli (2022) | Saving and portfolio-level investing rules, with historical assumptions, counterexamples, and limits |

## Coverage and validation

### Three books behind the household decision

Suppose a new job pays more but moves most of the difference into a year-end bonus. Will the household be able to meet a tuition bill in September? The timing of cash, the employer's power to determine the payout and the alternative use of the household's time can change the answer independently. The [chapter review](fidelity-ledger/chapter-2026-12-27/README.md) traces these distinctions to *Basic Economics*, *Principles of Corporate Finance* and *Games and Information*. It includes textbook reviews, appendices and cases, with reasons to leave some material out. The local 8,500-token limit still applies to each module.

### What kind of distillation this is

Source modules identify the reasoning, examples and limits behind a decision. The [synthesis](references/synthesis-and-examples.md) separates the planner’s own examples and reconstructions from the books. The textbook’s historical US rules, terms, rates and professional standards require verification against current authority and actual policy documents.

### Provenance

Built in the multi-source skill-library pattern (see [Books-to-Skill-Refs](https://github.com/ariel-lee-1023/Books-to-Skill-Refs)). The nine source books remain the property of their respective rights holders.

The 2026-12-27 revision follows this repository’s existing descriptive module paths. Original source books and extraction files are not included. See [the source and coverage ledger](fidelity-ledger/source-and-coverage-ledger.md) for retained and excluded material and [evaluation](fidelity-ledger/evaluation.md) for what was actually checked. The [source audit](fidelity-ledger/coverage-audit.md) details the chapter review, checks against original tables, conflicting figures and exclusions. The [validation record](fidelity-ledger/validation.json) distinguishes generic and native checks. A [four-question comparison](fidelity-ledger/chapter-2026-12-27/development/README.md) tests the use of the revised chapters. The separate acceptance suite remains unrun.

The [household examples](references/synthesis-and-examples.md) show how the answer can change when twelve college bills are paid on their own dates, an insurer pays only after a loss, or monthly interest continues after retirement. The [calculation checks](fidelity-ledger/calculation-checks.md) reproduce the arithmetic and preserve differences from the printed examples. The readings use nine works. A matching PDF and Markdown count as two representations of one work.

The [second review](fidelity-ledger/depth-review-2026-12-27.md) gives a question, a map of the work, decisive passages and limits for every title. The [updated allocation](fidelity-ledger/depth-allocation-2026-12-27.md) compares both versions. The [first review](fidelity-ledger/source-review-2026-12-27.md) and [earlier figures](fidelity-ledger/allocation-2026-12-27.md) remain available.

The [cash budget](references/corporate-finance.md) shows how a financing plan can balance on paper and still miss its cash floor. Under the manager’s original estimate of supplier credit, the reduced bank line leaves a gap of 7.23 million. The [arithmetic checks](fidelity-ledger/calculation-checks.md) let a reader change the assumptions.

## Limits

### Scope and limitations

Strong on stage-aware accumulation, empirical investing decisions with explicit limits, debt classification, after-tax cost-of-capital arithmetic, multi-goal liquidity, foundation-first ordering, and life-stage utility tradeoffs.

Out of scope by design: tax-return preparation, securities picking, single-objective factual lookups, and anything that requires a licensed advisor's signature. The skill is instructed to say so when the stakes warrant.

## License

[MIT](LICENSE) — covering the original work here: the skill structure, expert core, loading guidance, README, and the distillation text as written.

The underlying books keep their own terms and are not relicensed by this. See [NOTICE.md](NOTICE.md).
