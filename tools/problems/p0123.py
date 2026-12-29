"""123. Best Time to Buy and Sell Stock III"""

PROBLEM = dict(
    num=123,
    slug='best-time-to-buy-and-sell-stock-iii',
    title='Best Time to Buy and Sell Stock III',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
`prices[i]` is the stock price on day `i`. You may complete **at most two** transactions (buy then sell), and must sell before buying
again. Return the maximum profit.

**Example**
```
[3,3,5,0,0,3,1,4] → 6   (buy 0 sell 3, buy 1 sell 4)
[1,2,3,4,5]       → 4
[7,6,4,3,1]       → 0
```

**Constraints**
* `1 <= prices.length <= 10^5`; `0 <= prices[i] <= 10^5`
""",
    test=r"""
static BestTimeToBuyAndSellStockIII solution;

TEST(twoTrades) { expectEqual(6, solution.maxProfit({3, 3, 5, 0, 0, 3, 1, 4})); }

TEST(oneTradeEnough) { expectEqual(4, solution.maxProfit({1, 2, 3, 4, 5})); }

TEST(none) {
    expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1}));
    expectEqual(0, solution.maxProfit({1}));
}
""",
    versions=[
        dict(
            name='Split the time',
            idea='Choose a day, trade once before it and once after it.',
            approach=r"""
**Brute force over the split.** Two trades never overlap, so some day separates them. For each day, solve the simple problem with one trade on both sides. One side may also bring no profit.

* Time: **O(n²)** — two passes per split.
* Space: **O(1)**
""",
            code=r"""
class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int best = 0;
        for (int split = 0; split < std::ssize(prices); ++split)
            best =
                std::max(best, single(prices, 0, split) + single(prices, split, static_cast<int>(prices.size()) - 1));
        return best;
    }

private:
    int single(const std::vector<int>& prices, int from, int to) {
        int lowest = prices[from], profit = 0;
        for (int i = from; i <= to; ++i) {
            lowest = std::min(lowest, prices[i]);
            profit = std::max(profit, prices[i] - lowest);
        }
        return profit;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P) {
  const n = P.length, S = (f, t) => { let l = f, B = [0, f, f]; for (let i = f; i <= t; i++) { if (P[i] < P[l]) l = i; if (P[i] - P[l] > B[0]) B = [P[i] - P[l], l, i]; } return B; }; let b = 0; A.step('Trade once before and once after a split.', A.arr('prices', P)); for (let s = 0; s < n; s++) { const x = S(0, s), y = S(s, n - 1), t = x[0] + y[0], m = t > b; b = Math.max(b, t); A.step(`Split at day ${s}: ${x[0]} + ${y[0]} = ${t}${m ? ', a new maximum' : ''}.`, A.arr('prices', P, { hl: { [s]: 'cur', ...(x[0] ? { [x[1]]: 'sel', [x[2]]: 'ok' } : {}), ...(y[0] ? { [y[1]]: 'sel', [y[2]]: 'ok' } : {}) } }), A.vars({ before: x[0], after: y[0], best: b })); } A.step(`Largest profit ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two trades', '[3,3,5,0,0,3,1,4]', () => run([3, 3, 5, 0, 0, 3, 1, 4]));
A.scenario('Only falling', '[7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
""",
        ),
        dict(
            name='Best trade before and after',
            idea='Compute both sides for all splits with one pass each.',
            approach=r"""
**Prefix and suffix.** `before[i]` is the best single trade up to day `i`; it grows from the left with the lowest price. The best trade from day `i` on is built from the right with the highest price, so it can be combined at once.

* Time: **O(n)** — two passes.
* Space: **O(n)** — one array.
""",
            code=r"""
class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int n = std::ssize(prices);
        std::vector<int> before(n);
        int lowest = prices[0];
        for (int i = 1; i < n; ++i) {
            lowest = std::min(lowest, prices[i]);
            before[i] = std::max(before[i - 1], prices[i] - lowest);
        }
        int highest = 0, after = 0, best = 0;
        for (int i = n - 1; i >= 0; --i) {
            highest = std::max(highest, prices[i]);
            after = std::max(after, highest - prices[i]);
            best = std::max(best, before[i] + after);
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P) {
  const n = P.length, B = [0]; let l = P[0]; A.step('From the left: the best trade up to each day.', A.arr('prices', P)); for (let i = 1; i < n; i++) { l = Math.min(l, P[i]); B[i] = Math.max(B[i - 1], P[i] - l); A.step(`Day ${i}: lowest price ${l}, best trade ${B[i]}.`, A.arr('prices', P, { hl: { [i]: 'cur' } }), A.arr('before', B, { hl: { [i]: 'ok' } })); } let h = 0, a = 0, b = 0; for (let i = n - 1; i >= 0; i--) { h = Math.max(h, P[i]); a = Math.max(a, h - P[i]); const s = B[i] + a, m = s > b; b = Math.max(b, s); A.step(`Day ${i} from the right: ${B[i]} before + ${a} after = ${s}${m ? ', a new maximum' : ''}.`, A.arr('prices', P, { hl: { [i]: 'cur' } }), A.arr('before', B, { hl: { [i]: m ? 'ok' : 'sel' } }), A.vars({ after: a, best: b })); } A.step(`Largest profit ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two trades', '[3,3,5,0,0,3,1,4]', () => run([3, 3, 5, 0, 0, 3, 1, 4]));
A.scenario('One trade is enough', '[1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Four-state machine',
            idea='Track four running best balances: after the 1st buy, 1st sell, 2nd buy and 2nd sell.',
            approach=r"""
**State machine.** `buy1` = best balance after the first buy (`max(buy1, -p)`), `sell1 = max(sell1, buy1 + p)`,
`buy2 = max(buy2, sell1 - p)`, `sell2 = max(sell2, buy2 + p)`. Each state builds on the one before it, on the same day, which is
harmless (it amounts to a zero-profit trade).

* Time: **O(n)** — one pass.
* Space: **O(1)** — four numbers.
""",
            code=r"""
class BestTimeToBuyAndSellStockIII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int buy1 = INT_MIN, sell1 = 0, buy2 = INT_MIN, sell2 = 0;
        for (int p : prices) {
            buy1 = std::max(buy1, -p);
            sell1 = std::max(sell1, buy1 + p);
            buy2 = std::max(buy2, sell1 - p);
            sell2 = std::max(sell2, buy2 + p);
        }
        return sell2;
    }
};
""",
            trace=r"""
function run(p) {
  let b1 = -Infinity, s1 = 0, b2 = -Infinity, s2 = 0;
  const f = v => (v === -Infinity ? '−∞' : v);
  A.step('Four running balances: after the first buy, the first sell, the second buy and the second sell. Each builds on the one before.', A.arr('prices', p), A.vars({ buy1: '−∞', sell1: 0, buy2: '−∞', sell2: 0 }));
  p.forEach((x, i) => {
    b1 = Math.max(b1, -x); s1 = Math.max(s1, b1 + x); b2 = Math.max(b2, s1 - x); s2 = Math.max(s2, b2 + x);
    A.step(`Day ${i}, price ${x}: buy1 = ${f(b1)}, sell1 = ${s1}, buy2 = ${f(b2)}, sell2 = ${s2}.`, A.arr('prices', p, { hl: { [i]: 'cur' } }), A.vars({ buy1: f(b1), sell1: s1, buy2: f(b2), sell2: s2 }));
  });
  A.step(`The best profit with at most two trades is ${s2}.`, A.text('Result', s2, 'ok'));
}
A.scenario('Two trades', 'prices = [3,3,5,0,0,3,1,4]', () => run([3, 3, 5, 0, 0, 3, 1, 4]));
""",
        ),
    ],
)
