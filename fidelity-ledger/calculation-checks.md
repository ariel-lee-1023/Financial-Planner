# Checking the timing and arithmetic

The [source review](depth-review-2026-12-27.md) identifies each book. The [worked comparisons](../references/synthesis-and-examples.md) separate hypothetical household decisions from the examples in the books.

Run the following block as ordinary Python 3, using the standard library only. In the reviewed version the result was **91 arithmetic comparisons passed**. Every comparison is an arithmetic identity, a rounded result or a boundary check under stated assumptions. These are not tests of the empirical validity of the assumptions, actual market returns or the quality of an answer to a client.

## What to check when an amount differs

- Identify the owner, account, date, rate period and any payment still due. For the retirement comparison in [Appendix E](../references/value-of-debt.md) the second calculation begins with the printed investment balance at age 65. Carrying the extra cents from accumulation instead changes the terminal figures by less than $4.
- In the [MBA example](../references/just-keep-buying.md) move both the increase in earnings and the lost salaries to enrollment. In the [school funding case](../references/financial-planning-process.md) simulate every balance after charging each bill on its own date.
- If an earlier choice changes the balance, start the next period with the changed balance. The [cash budget](../references/corporate-finance.md) uses millions. The [time to tenfold growth](../references/wealth-ladder.md) uses millions in constant purchasing power.
- Self-Test 30.3 cuts the bank line alone. The second quarter starts with 25 in cash, no unused line and 30.6 of deferred bills to settle. Leaving the manager’s estimate of supplier capacity at 100 produces the gap below. A larger deferral, a lower reserve or a different payment calendar would change the conclusion.
- The bank in the [car example](../references/games-and-information.md) receives 12 under repayment and 7 after repossession. The borrower can be indifferent between those two outcomes even though the bank has a strict preference.
- A [daily forecast score](../references/superforecasting.md) and an average over the days a revision was filed can disagree. Different outcomes and weights are distinct from rounding differences.

```python
"""Run with Python 3. Compare rounded outputs after computing in full precision."""
from itertools import permutations, combinations
from math import isclose, log, ceil

checks = []

def check(label, actual, target, tolerance=1e-6):
    if not isclose(actual, target, rel_tol=0, abs_tol=tolerance):
        raise ValueError(f"{label}: got {actual}, expected {target}")
    checks.append(label)

def grow(opening, rate, end_payment, periods):
    balance = opening
    for _ in range(periods):
        balance = balance * (1 + rate) + end_payment
    return balance

# Pool costs and household cash after a loss.
check("vandalism before", 1_000 / 10_000, 0.10)
check("vandalism after", 1_000 / 5_000, 0.20)
check("pool with both types", .60 * .50 + .40 * .75, .60)
check("theft at hidden low care", .75 * 12, 9)
check("partial indemnity with care", 6 - .50 * 8, 2)
check("premium crossover", (600 - 250) / (2_000 - 500), 7 / 30)
check("larger deductible gap", 2_000 - (1_500 - 250), 750)
check("smaller deductible cushion", 1_500 - 600 - 500, 400)

# An incremental financing requirement follows earlier decisions.
projects = [(8, 18), (5, 16), (5, 12)]
for budget, optimum in [(9, 18), (10, 28)]:
    choices = (c for size in range(4) for c in combinations(projects, size))
    values = [sum(v for _, v in c) for c in choices if sum(p for p, _ in c) <= budget]
    check(f"project budget {budget}", max(values), optimum)
check("grant difference at printed prices", 100_000 * (7.40 - 5.26), 214_000)
check("distressed owner", 15 - (35 - 27) - 10, -3)
check("Q2 unfinanced need", 25 - (30.4 - 141 - 72.6), 208.2)
check("Q2 incremental requirement", 72.6 + 100*.025 + 10.6*1.05 + 25*.02, 86.73)

# The timing of the claim and the repayment tie.
check("claim versus premiums only", 9_000 - 10_000, -1_000)
check("claim after investment", 9_000 + 3_000 - 10_000, 2_000)
check("borrower indifferent after work", 15 + 12 - 12 - 5, 15 - 5)
check("bank on repossession after work", 7 - 11, -4)
check("bank on repayment", 12 - 11, 1)
check("borrower after leisure and settlement", 8 + 12 - 8, 12)
check("bank on settlement", 8 - 11, -3)

# Circular File, two market-value balance sheets. The loss of 5 is stipulated.
check("owner gain on risky investment", ((30 - 2) - (27 - 5)) - (30 - 27), 3)

# Self-Test 30.3. Figures in millions. Only the bank line changes.
line = 80
supplier_capacity = 100
sold = 25
floor = 25
deferred_q1 = floor - (30.4 - 141 + sold + line)
required_q2 = 72.6 + line * .025 + deferred_q1 * 1.05 + sold * .02
check("new deferral in Q1", deferred_q1, 30.6)
check("reduced line, Q2", required_q2, 107.23)
check("published deferral, one decimal", round(required_q2, 1), 107.2)
check("unmet at the original supplier estimate", required_q2 - supplier_capacity, 7.23)
check("reserve with 100 of new bills deferred", floor + supplier_capacity - required_q2, 17.77)

# Chapter 7 endnote sensitivity. Assume a distinct hearing.
prior = .80
check("new hearing after selection", prior*.20 / (prior*.20 + (1-prior)*.95), 16/35)

# Score each day with both outcomes.
def binary_loss(p, outcome):
    return (outcome - p)**2 + ((1 - outcome) - (1 - p))**2
losses = [binary_loss(p, 1) for p in [.60] + [.75]*7]
check("all eight days", sum(losses) / len(losses), .149375)
check("only entry days", (losses[0] + losses[1]) / 2, .2225)
check("confirmation posterior", 23*.20 / (23*.20 + .95), .8288, .00005)
check("bonus delay posterior", .20*.60 / (.20*.60 + .80*.20), 3/7)
check("miss after extension", 4_000 - (3_000 - 80), 1_080)

# Tuition. Count bills and deposit dates independently.
def college(rate, deposits):
    bill = [0.0] * 18
    for entry in [8, 12, 14]:
        for t in range(entry, entry+4):
            bill[t] += 21_420 * .75 * 1.07**t
    fees = sum(x / (1+rate)**t for t, x in enumerate(bill))
    annuity = sum((1+rate)**-t for t in range(deposits))
    deposit = (fees - 30_000) / annuity
    balance = 30_000
    for t, payment in enumerate(bill):
        if t:
            balance *= 1 + rate
        if t < deposits:
            balance += deposit
        balance -= payment
        if balance < -1e-6:
            raise ValueError(f"tuition gap in year {t}")
        if rate == .06 and deposits == 14 and t == 13:
            check("end of contribution period", balance, 237_071, .5)
    check(f"tuition closing balance {rate} {deposits}", balance, 0)
    return deposit

for rate, years, expected in [
    (.06, 14, 19_034.35), (.08, 14, 15_851.91),
    (.06, 17, 16_886.47), (.08, 17, 14_327.14)
]:
    check(f"tuition deposits {rate} {years}", college(rate, years), expected, .005)
check("equal growth and discount", college(.07,14),
      (12 * 16_065 - 30_000) / sum(1.07**-t for t in range(14)))
check("Figure 10.5 four school years", sum([82_905, 87_050, 91_403, 95_973]), 357_331)
check("Figure 10.5 with base", 357_331 + 39_879, 397_210)
check("financing figure difference", 3_284.96 - 1_784.10, 1_500.86)

# Dated withdrawals and deposits.
for r, end, start in [(.03, 208_957.77, 215_226.51), (.05, 169_127.33, 177_583.70)]:
    for first, target in [(1, end), (0, start)]:
        amount = sum(12_000 * (1+r)**-t for t in range(first, first+25))
        check(f"25 withdrawals {r} {first}", amount, target, .005)
check("delaying ten years, money only", 100 * 1.08**10, 216, .5)
for first, target in [(-.10, 164_155), (.10, 60_351)]:
    mid = grow(0, first, 5_000, 10)
    check(f"deposit sequence {first}", grow(mid, -first, 5_000, 10), target, .5)
check("equal lump-sum product", 10_000 * .75 * .90 * 1.10 * 1.25, 9_281.25)
check("Annie opening decade", grow(0, .04, 50_000, 10), 600_305, .5)
check("Bobby revised target", (200_000 - 10_000 - 14_800)*25, 4_380_000)
lost = sum(75_000 / 1.04**t for t in [1, 2])
earned = sum(20_000 / 1.04**t for t in range(3, 43))
check("upfront tuition", earned - lost, 224_533.54, .005)
check("graduate value of raises", earned * 1.04**2, 395_855.48, .005)

# Equal monthly outlays, balances excluding the house.
loan_rate, investment_rate = .03/12, .06/12
payment = 300_000 * loan_rate / (1 - (1 + loan_rate)**-360)
check("scheduled payment", payment, 1_264.81, .005)
check("rounded loan leaves debt", grow(300_000, loan_rate, -1_250, 360), 8_631.56, .005)
loan, portfolio = 300_000, 0
for month in range(1, 361):
    loan *= 1 + loan_rate
    paid = min(2_500, loan)
    loan -= paid
    portfolio = portfolio * (1 + investment_rate) + 2_500 - paid
    if month == 142:
        check("loan after month 142", loan, 2_115.71, .005)
    if month == 143:
        check("last payment", paid, 2_121, .005)
check("accelerated", portfolio - loan, 976_843, .5)
check("scheduled", grow(0, investment_rate, 2_500 - payment, 360), 1_240_765, .5)
check("interest only, net", grow(0, investment_rate, 1_750, 360) - 300_000, 1_457_901, .5)
for months, result in [(217, 975_724.90), (218, 983_103.53)]:
    check(f"full deposits {months}", grow(0, investment_rate, 2_500, months), result, .005)
for withdrawal, result in [(7_500, 4_325_938.26), (8_250, 2_832_320.21)]:
    check(f"age 105 invested {withdrawal}", grow(1_757_901, investment_rate,
          -withdrawal, 480), result, .005)
for transfer, result in [(1_500, 1_411_129.69), (1_800, 1_653_093.75)]:
    check(f"taxable account {transfer}", grow(40_000, investment_rate,
          transfer, 324), result, .005)
winning = 0
for i, order in enumerate(permutations([.03, .08, .16])):
    balance = 100_000
    for annual in order:
        balance = grow(balance, annual, 10_000, 10)
    winning += balance > grow(100_000, .09, 10_000, 30)
    check(f"Oliver {order}", balance / 1e6,
          [3.224, 2.977, 2.858, 2.540, 2.291, 2.208][i], .0005)
check("orders above steady growth", winning, 3)
check("cash reserve after larger down payment", (30_000 - 3_000) / 5_000, 5.4)
check("forced sale gap", 400_000 - 500_000 * .80 * .95, 20_000)

# Margins, timing and the direction of a comparison.
check("extra mowing profit", 6 * 50 * .85 - 8 * 20, 95)
check("annual spending difference", 55_233 - 52_532, 2_701)
check("income share, moved down", 52_532 / 88_631 * 100, 59.3, .05)
check("income share, stayed", 55_233 / 113_876 * 100, 48.5, .05)
full = grow(0, .07, 10_000, 40)
check("forty deposits", full, 1_996_351, .5)
check("first ten at year forty", grow(0, .07, 10_000, 10)*1.07**30 / full, .5268, .00005)
for addition, expected in zip([0, .1, .2, .3], [48, 29, 22, 17]):
    root = log((10 + addition/.05)/(1 + addition/.05), 1.05)
    check(f"first qualifying year {addition}", ceil(root), expected)
    if not grow(1, .05, addition, expected - 1) < 10 <= grow(1, .05, addition, expected):
        raise ValueError("year-end crossing")
print(f"{len(checks)} arithmetic comparisons passed")
```
