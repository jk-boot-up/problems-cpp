"""714. Best Time to Buy and Sell Stock with Transaction Fee"""

PROBLEM = dict(
    num=714,
    slug='best-time-to-buy-and-sell-stock-with-transaction-fee',
    title='Best Time to Buy and Sell Stock with Transaction Fee',
    diff='Medium',
    topic='1D DP',
    spec=r"""
You may trade as many times as you like, holding at most one share, and every sale costs `fee`. Return the maximum profit.

**Example**
```
prices = [1,3,2,8,4,9], fee = 2 → 8   ((8 − 1 − 2) + (9 − 4 − 2))
```

**Constraints**
* `1 <= prices.length <= 5 * 10^4`
""",
    test=r"""
static StockWithFee solution;

TEST(examples) {
    expectEqual(8, solution.maxProfit({1, 3, 2, 8, 4, 9}, 2));
    expectEqual(6, solution.maxProfit({1, 3, 7, 5, 10, 3}, 3));
}
""",
    versions=[
        dict(
            name='Table over sale days',
            idea='For each day, try all earlier days as the last purchase.',
            approach=r"""
**DP over days.** `best[i]` is the largest profit in the first `i` days. Either the last day brings no sale, or a share from day `j` is sold; then the profit is `best[j]` plus the difference minus the fee.

* Time: **O(n²)** — all pairs of purchase and sale.
* Space: **O(n)** — one value per day.
""",
            code=r"""
class StockWithFee {
public:
    int maxProfit(const std::vector<int>& prices, int fee) {
        int n = std::ssize(prices);
        std::vector<int> best(n + 1);
        for (int i = 1; i <= n; ++i) {
            best[i] = best[i - 1];
            for (int j = 0; j < i; ++j) best[i] = std::max(best[i], best[j] + prices[i - 1] - prices[j] - fee);
        }
        return best[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, f) {
  const n = P.length, B = [0]; A.step(`Each sale costs ${f}.`, A.arr('prices', P), A.arr('best before each day', B)); for (let i = 1; i <= n; i++) { let v = B[i - 1], q = -1; for (let j = 0; j < i; j++) { const s = B[j] + P[i - 1] - P[j] - f; if (s > v) { v = s; q = j; } } B.push(v); A.step(q < 0 ? `Day ${i - 1}: no sale is better, the profit stays ${v}.` : `Day ${i - 1}: buy on day ${q} and sell now, ${B[q]} + ${P[i - 1]} - ${P[q]} - ${f} = ${v}.`, A.arr('prices', P, { hl: { [i - 1]: 'cur', ...(q >= 0 ? { [q]: 'sel' } : {}) } }), A.arr('best before each day', B, { hl: { [i]: q < 0 ? 'cur' : 'ok' } })); } A.step(`Largest profit ${B[n]}.`, A.text('Result', B[n], 'ok'));
}
A.scenario('Two trades', '[1,3,2,8,4,9], fee 2', () => run([1, 3, 2, 8, 4, 9], 2));
A.scenario('Fee is too high', '[4,5,6], fee 3', () => run([4, 5, 6], 3));
""",
        ),
        dict(
            name='Two-state machine',
            idea='Two states: holding or not; selling pays the fee.',
            approach=r"""
**DP.** `cash = max(cash, hold + p - fee)` (sell today) and `hold = max(hold, cash - p)` (buy today).

* Time: **O(n)** — one pass.
* Space: **O(1)** — two numbers.
""",
            code=r"""
class StockWithFee {
public:
    int maxProfit(const std::vector<int>& prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int p : prices) {
            cash = std::max(cash, hold + p - fee);
            hold = std::max(hold, cash - p);
        }
        return cash;
    }
};
""",
            trace=r"""
function run(p, fee) {
  let cash = 0, hold = -p[0];
  A.step(`cash: best balance with no share. hold: best balance while holding one. Every sale pays ${fee}.`, A.arr('prices', p), A.vars({ cash, hold }));
  p.forEach((x, i) => { const sell = hold + x - fee; cash = Math.max(cash, sell); hold = Math.max(hold, cash - x); A.step(`Day ${i} (${x}): selling now would leave ${sell}, so cash = ${cash}. Buying now would leave ${cash - x}, so hold = ${hold}.`, A.arr('prices', p, { hl: { [i]: 'cur' } }), A.vars({ cash, hold })); });
  A.step(`Best profit: ${cash}.`, A.text('Result', cash, 'ok'));
}
A.scenario('Classic', 'prices = [1,3,2,8,4,9], fee = 2', () => run([1, 3, 2, 8, 4, 9], 2));
""",
        ),
    ],
)
