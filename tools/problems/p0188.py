"""188. Best Time to Buy and Sell Stock IV"""

PROBLEM = dict(
    num=188,
    slug='best-time-to-buy-and-sell-stock-iv',
    title='Best Time to Buy and Sell Stock IV',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
You may complete **at most `k`** transactions (buy then sell, never holding two shares). Return the maximum profit.

**Example**
```
k = 2, prices = [2,4,1]         → 2
k = 2, prices = [3,2,6,5,0,3]   → 7
```

**Constraints**
* `1 <= k <= 100`; `1 <= prices.length <= 1000`
""",
    test=r"""
static BestTimeToBuyAndSellStockIV solution;

TEST(examples) {
    expectEqual(2, solution.maxProfit(2, {2, 4, 1}));
    expectEqual(7, solution.maxProfit(2, {3, 2, 6, 5, 0, 3}));
}

TEST(limitBinds) {
    expectEqual(6, solution.maxProfit(1, {1, 3, 1, 7}));
    expectEqual(8, solution.maxProfit(2, {1, 3, 1, 7}));
}

TEST(largeK) { expectEqual(8, solution.maxProfit(100, {1, 3, 1, 7})); }
""",
    versions=[
        dict(
            name='Table of trades and days',
            idea='Store the best profit for every number of trades up to every day.',
            approach=r"""
**Full DP table.** `best[t][day]` is either the value of the day before, or a sale today: `price` plus the best earlier state "`t - 1` trades finished, then bought". This best purchase is carried along the row, so each cell needs constant work.

* Time: **O(n · k)** — one step per cell.
* Space: **O(n · k)** — the table.
""",
            code=r"""
class BestTimeToBuyAndSellStockIV {
public:
    int maxProfit(int k, const std::vector<int>& prices) {
        int n = std::ssize(prices);
        int trades = std::min(k, n / 2);
        std::vector<std::vector<int>> best(trades + 1, std::vector<int>(n));
        for (int t = 1; t <= trades; ++t) {
            int bought = -prices[0];
            for (int day = 1; day < n; ++day) {
                best[t][day] = std::max(best[t][day - 1], bought + prices[day]);
                bought = std::max(bought, best[t - 1][day] - prices[day]);
            }
        }
        return n == 0 ? 0 : best[trades][n - 1];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(k, P) {
  const n = P.length, T = Math.min(k, n >> 1), B = [...Array(T + 1)].map((_, t) => new Array(n).fill(t ? '' : 0)); A.step(`At most ${T} trade${T === 1 ? '' : 's'} fit into ${n} days.`, A.arr('prices', P), A.grid('best profit (row = trades)', B)); for (let t = 1; t <= T; t++) { let b = -P[0]; B[t][0] = 0; for (let d = 1; d < n; d++) { const s = b + P[d], o = s > B[t][d - 1]; B[t][d] = Math.max(B[t][d - 1], s); A.step(`${t} trade${t > 1 ? 's' : ''}, day ${d}: selling gives ${b} + ${P[d]} = ${s}${o ? '' : `, keep ${B[t][d]}`}.`, A.arr('prices', P, { hl: { [d]: 'cur' } }), A.grid('best profit (row = trades)', B, { hl: { [`${t},${d}`]: o ? 'ok' : 'cur' } }), A.vars({ 'best purchase': b })); b = Math.max(b, B[t - 1][d] - P[d]); } } A.step(`Largest profit ${B[T][n - 1]}.`, A.text('Result', B[T][n - 1], 'ok'));
}
A.scenario('Two trades', '[3,2,6,5,0,3]', () => run(2, [3, 2, 6, 5, 0, 3]));
A.scenario('One trade only', '[1,3,1,7], k = 1', () => run(1, [1, 3, 1, 7]));
""",
        ),
        dict(
            name='k-state machine',
            idea='Generalize the two-trade state machine to k trades: buy[t] and sell[t] for t = 1..k.',
            approach=r"""
**Arrays of states.** For each price and each `t = 1..k`: `buy[t] = max(buy[t], sell[t-1] - p)` and `sell[t] = max(sell[t], buy[t] + p)`.
If `k >= n/2`, the limit never binds, so simply add every positive daily rise (as in Stock II).

* Time: **O(n·k)** — k state updates per day.
* Space: **O(k)** — two arrays of size k + 1.
""",
            code=r"""
class BestTimeToBuyAndSellStockIV {
public:
    int maxProfit(int k, const std::vector<int>& prices) {
        int n = std::ssize(prices);
        if (k >= n / 2) {
            int profit = 0;
            for (int i = 1; i < n; ++i) profit += std::max(0, prices[i] - prices[i - 1]);
            return profit;
        }
        std::vector<int> buy(k + 1);
        std::vector<int> sell(k + 1);
        std::fill(buy.begin(), buy.end(), INT_MIN);
        for (int p : prices) {
            for (int t = 1; t <= k; ++t) {
                buy[t] = std::max(buy[t], sell[t - 1] - p);
                sell[t] = std::max(sell[t], buy[t] + p);
            }
        }
        return sell[k];
    }
};
""",
            trace=r"""
const dpGrid = (label, dp, hl, rowHead, colHead) => {
  const g = [[''].concat(colHead)].concat(dp.map((r, i) => [rowHead[i]].concat(r.map(v => (v === Infinity ? '∞' : v === null || v === undefined ? '' : v === true ? 'T' : v === false ? 'F' : v)))));
  const o = []; Object.entries(hl || {}).forEach(([k, c]) => { const [i, j] = k.split(',').map(Number); o.push([`${i + 1},${j + 1}`, c]); });
  for (let j = 0; j <= colHead.length; j++) o.push([`0,${j}`, 'dim']); for (let i = 1; i <= rowHead.length; i++) o.push([`${i},0`, 'dim']);
  return A.grid(label, g, { hl: o });
};

function run(k, p) {
  const buy = new Array(k + 1).fill(-Infinity), sell = new Array(k + 1).fill(0);
  const f = v => (v === -Infinity ? '−∞' : v);
  const table = () => dpGrid('states', [buy.slice(1).map(f), sell.slice(1)], {}, ['buy', 'sell'], [...Array(k)].map((_, t) => `t${t + 1}`));
  A.step(`buy[t] is the best balance while holding during trade t; sell[t] is the best after completing t trades. k = ${k}.`, A.arr('prices', p), table());
  p.forEach((x, i) => {
    for (let t = 1; t <= k; t++) { buy[t] = Math.max(buy[t], sell[t - 1] - x); sell[t] = Math.max(sell[t], buy[t] + x); }
    A.step(`Day ${i}, price ${x}: update every trade's buy and sell states.`, A.arr('prices', p, { hl: { [i]: 'cur' } }), table());
  });
  A.step(`The best profit with at most ${k} trades is ${sell[k]}.`, A.text('Result', sell[k], 'ok'));
}
A.scenario('k = 2', 'prices = [3,2,6,5,0,3]', () => run(2, [3, 2, 6, 5, 0, 3]));
""",
        ),
    ],
)
