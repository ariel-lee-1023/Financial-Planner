# Principles of Corporate Finance — Brealey, Myers, Allen & Edmans (14th ed.)

**Format**: Markdown checked against PDF | **Pages**: 1,057 PDF leaves | **Sections**: 34 chapters, selected topics | **Depth**: study

**Source**: McGraw Hill, international edition, copyright 2023, ISBN 9781265074159. Page references use the printed numbers.

## Mental Model (read first)

The opportunity cost of capital is the expected return available on an alternative with comparable risk. The rate a lender offers can reflect existing collateral or borrowing capacity even when the proposed use of the money is risky. Separate what the investment adds, what financing changes and which later decisions can still be made after learning more. (Ch. 2, “The Opportunity Cost of Capital,” chs. 9–10, 18, 23.)

## Frameworks & Structure

### Value the difference between plans — chapters 2–3, 5–6

1. Compare dated cash flows with and without the commitment. Include opportunity costs, effects on other activities, funds tied up and later released, and actual changes in tax payments. Omit irrecoverable past costs. Match nominal cash flows to nominal rates or real flows to real rates. (§6-1.)
2. Value the operating investment first, excluding interest and principal payments. Treat financing consistently in a separate step. At a constant opportunity cost r, net present value is `NPV = −initial outlay + Σ expected incremental cash flow at t / (1 + r)^t`. With varying rates, apply the discount factor for each date. Identical claims to a risk-free dollar on the same date have equal value under the law of one price. (Chs. 2–3, §§5-1, 6-1.)
3. An unconstrained firm adds value by taking positive-NPV investments. For mutually exclusive alternatives, compare incremental value on a common basis. With limited capital or other binding constraints, the feasible combination matters. Payback ignores later proceeds. Accounting return misses timing. Internal rates of return can misrank alternatives of different scales or lives, change interpretation for borrowing, or multiply when cash flows change sign more than once. (§§5-2–5-4, 6-4.)

### Separate forecast error from the market price of risk — chapters 7–9

- **Diversification.** For weights a and b, portfolio variance is `a²σ₁² + b²σ₂² + 2abρσ₁σ₂`. The two off-diagonal entries in Figure 7.10 are both needed. As an equally weighted portfolio grows, average covariance increasingly determines total variance. Exposures to the same economic shock can persist across many holdings. Investors able to diversify cheaply need not pay a premium merely for combining unrelated businesses. (§§7-3–7-5, p. 197.)
- **Systematic risk.** In the CAPM, expected return is the risk-free rate plus beta times the expected market premium. Beta measures covariance with the market divided by market variance. Multifactor models allow several sources of systematic exposure. These are pricing models for diversified investors. The use of funds determines the relevant project risk. (Ch. 8, equations 8.1, 8.3 and discussion of arbitrage pricing, §9-1.)
- **Expected cash flow.** Include adverse branches and their probabilities, even for diversifiable risks. A central or most likely outcome may exceed the mean. Correct optimism in the forecast itself. Adding an arbitrary amount to the discount rate instead compounds the penalty each period and can severely undervalue distant receipts. (§9-3, Example 9.4, Table 9.3.)
- **Certainty equivalents.** Either discount expected cash flows at a rate appropriate to their risk or convert them into equivalent certain amounts and discount those at the risk-free rate. Applying both risk adjustments to the same exposure double counts it. A single constant adjusted rate embeds progressively larger proportional deductions in later years. (§9-4.)

### Find the assumption that changes the decision — §§10-1–10-3

| Question | Procedure | Limit |
|---|---|---|
| Which estimate deserves work? | Vary one input at a time, recompute NPV and rank the changes. A tornado diagram shows the spread for each input. | Different definitions of pessimism distort the ranking. The extremes of separate inputs do not produce a probability distribution for total cash flow. (Figure 10.1, pp. 279–280.) |
| Which joint shock matters? | Describe a plausible change in the environment. Link prices, costs, demand and funding needs consistently, then specify how the plan would respond. | A stress scenario is a test of exposure. Its construction alone says little about its probability. (Pp. 280–281.) |
| How far can one input move before value disappears? | Solve for the input making NPV zero. Distinguish this from sales that cover costs and depreciation. | Accounting break-even can leave capital earning less than its opportunity cost. Fixed costs amplify the effect of weak sales. (Tables 10.3–10.4, p. 282.) |
| Is it worth learning more? | Identify the damage that testing could avert by changing the decision or design. Compare its probability-weighted value with the cost of testing. | Information that leaves the response unchanged offers little decision value. (P. 279.) |

### Value an actual choice — §§10-3, 23-1–23-6, 26-3

A decision tree distinguishes chance events from choices. Work back from the last decision, retaining the best available action conditional on what will be known then. At a chance branch, allow for the probability of reaching each outcome. Avoid valuing the same flexibility twice when the forecast already includes contingent action. (Figure 10.3, pp. 289–291, §23-3 note 6.)

- **Delay.** Compare investing now with keeping the right to invest later. Waiting can prevent a bad commitment if uncertainty will resolve. The cash flows forfeited in the meantime can justify immediate action even under considerable uncertainty. (§23-3.)
- **Expand or stage.** A pilot can create the opportunity to scale after evidence arrives. The next expenditure remains a choice. Count the extra cost of reserving capacity and the future investment needed to use it. (§§10-3, 23-1–23-2.)
- **Abandon or pause.** Compare continuation with the value recoverable on exit. Fixed costs to stop and restart can produce different switching thresholds. Between them, continuing an operating asset and keeping an idle asset idle can both be rational. (§23-4, Figure 23.5, p. 677.)

For the outboard project, technology B allows management to sell when demand is sluggish. The weak branch contains $1.5 million of operating cash and $17 million on sale, or $18.5 million in all. Under buoyant demand the continuation payoff is $22.5 million. Adding sale proceeds to continued use in both branches would double-count the asset. Standard equipment with an active resale market can support such an exit. Specialized know-how may have little resale value, and disposal obligations can make the net proceeds negative. (Example 10.2 and Fig. 10.2.)
- **Switch or cancel.** Flexible production permits a change of inputs or outputs. A cancellable lease lets the lessee retain a favorable rate or leave when alternatives improve. The price premium compensates the party taking the other side of that right. (§§23-5, 26-3.)
- **Valuation limit.** Option pricing starts with the underlying asset. A traded replicating portfolio can discipline a financial option price. Where the underlying real asset cannot be traded, the arbitrage argument weakens. Applying market-based methods requires assumptions about access to comparable risks. (Ch. 22, §23-6.)

### Distinguish financing effects from the underlying investment — chapters 15–20

In the Modigliani–Miller perfect-market benchmark, changing leverage redistributes risk. Cheaper borrowing raises the required return on the riskier residual equity. Similarly, increasing the dividend while fixing investment and debt policy requires replacement capital and transfers value to new shareholders. (Chs. 15–16.)

When deductible corporate interest creates usable tax savings, the after-tax debt cost in the standard formula is `rD × (1 − Tc)`. **WACC** equals that cost times D/V plus the equity cost times E/V, with market values D and E, V = D + E and marginal corporate rate Tc. The firm's rate fits projects with its business risk and target financing mix. **Adjusted present value** instead adds the present value of financing effects, including shields and issue costs, to an all-equity base case. A shield already captured in WACC must stay out of the cash flows. (§§18-1, 18-4.)

The **trade-off theory** balances tax advantages against financial distress. The **pecking order** starts from information asymmetry. Internal funds come first, then safer external claims before equity. Observed leverage can reflect past funding needs even without a target ratio. **Financial slack** preserves access to promising investments when external funding is costly. Excess discretionary cash can also encourage managers to overinvest. Ownership and control can diverge. The case for broader stakeholder objectives depends on which assumptions behind shareholder-value maximization fail. (§§17-3–17-4, 19-1, 20-2–20-3.)

### Test access to cash when it matters — §§25-3, 27-1–27-2, 29-5, 30-1–30-3

Start with the cumulative funding requirement, including seasonal peaks. Trace the gap period by period. Track opening cash and outstanding debt, actual collections and payments, proceeds from liquidating assets, interest and lost earnings, amounts drawn, maturities, repayments and closing availability. A favorable year-end balance can conceal a midyear funding problem. Recompute for slower collections or lower sales. Test whether moving the outlay or matching debt maturity to the need changes the peak. (Figure 30.1, Tables 30.5–30.6, pp. 866–868.)

Reserve borrowing power can escape simple cash ratios. Distinguish a committed facility from a future application. Include the borrowing limit, duration, fees on unused capacity, interest on drawn funds, and the payment or refinancing required at maturity. A discount loan's effective rate uses proceeds actually received. Renegotiation depends in part on continued creditworthiness. (§§25-3, 29-5.)

Risk reduction is most valuable when a cash shortfall would cause distress or force a valuable commitment to be abandoned. Stabilizing receipts can be counterproductive if funding needs already rise and fall with those receipts. An insurer can spread independent losses, advise on prevention and assess claims. Common shocks resist pooling. Administration, selection, monitoring and weakened precautions can raise the premium above expected loss. (§§27-1–27-2.)

## Worked Example

**Otobai's machine pretest.** A project has an estimated NPV of ¥2.02 billion. A machine problem has a one-in-ten chance of reducing value by ¥2.50 billion, enough to leave NPV at −¥0.48 billion. A ¥0.10 billion pretest would let the firm resolve and correct the problem. The expected loss avoided is ¥0.25 billion, leaving ¥0.15 billion net of the test. This result depends on being able to avert the damage once detected. (§10-1, p. 279.)

The same sensitivity analysis gives little reason to spend heavily refining working capital. Even the pessimistic input leaves the project only slightly below break-even. A large range of plausible inputs matters less here than the loss management could still avert by acting on the result. (§10-1.)

## Decision Rules & Judgment

- Put the consequences of possible failure into the expected cash flows. Use the cost of capital to price the relevant systematic exposure. (§9-3.)
- When assumptions move together, test a coherent scenario before interpreting the sensitivity ranking. (§10-1.)
- Compare the cost of preserving an option with the actions it actually permits after new information arrives. (§§10-3, 23-3–23-6.)
- A plan that closes one period's gap by shifting payments forward has to fund those payments and their associated costs in the next period. (§30-3.)

## Key Takeaways

1. A financing quote alone cannot establish the value of the proposed use of funds.
2. Market pricing, the probability of loss and the ability to withstand a shortfall are distinct tests.
3. Optionality depends on timing, exercise costs and continued access to resources.
