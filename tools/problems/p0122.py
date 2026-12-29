"""122. Best Time to Buy and Sell Stock II"""

PROBLEM = dict(
    num=122,
    slug='best-time-to-buy-and-sell-stock-ii',
    title='Best Time to Buy and Sell Stock II',
    diff='Medium',
    topic='Array / String',
    spec=r"""
`prices[i]` is a stock's price on day `i`. You may buy and sell as many times as you like, but you can hold at most one share
at a time (you may sell and buy again on the same day). Return the maximum total profit.

**Example 1**
```
Input:  prices = [7,1,5,3,6,4]
Output: 7   (buy 1 → sell 5 = 4, buy 3 → sell 6 = 3)
```

**Example 2**
```
Input:  prices = [1,2,3,4,5]
Output: 4
```

**Example 3**
```
Input:  prices = [7,6,4,3,1]
Output: 0
```

**Constraints**
* `1 <= prices.length <= 3 * 10^4`
* `0 <= prices[i] <= 10^4`
""",
    test=r"""
static BestTimeToBuyAndSellStockII solution;

TEST(example1) { expectEqual(7, solution.maxProfit({7, 1, 5, 3, 6, 4})); }

TEST(increasing) { expectEqual(4, solution.maxProfit({1, 2, 3, 4, 5})); }

TEST(decreasing) { expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1})); }
""",
    versions=[
        dict(
            name='With and without a share',
            idea='Keep the best balance for both situations at the end of each day.',
            approach=r"""
**DP with two states.** `cash` is the best balance without a share, `share` the best one with a share. Each day, either nothing happens, or you sell (`share + price`), or you buy (`cash - price`). This pattern also works if fees or waiting days are added.

* Time: **O(n)** — constant work per day.
* Space: **O(1)** — two values.
""",
            code=r"""
class BestTimeToBuyAndSellStockII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int cash = 0, share = -prices[0];
        for (int price : prices) {
            cash = std::max(cash, share + price);
            share = std::max(share, cash - price);
        }
        return cash;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(P) {
  let c = 0, s = -P[0]; A.step(`Buying on day 0 leads to a balance of ${s}.`, A.arr('prices', P), A.vars({ cash: c, share: s })); P.forEach((p, i) => { const a = Math.max(c, s + p), b = Math.max(s, a - p), x = a > c, y = b > s; c = a; s = b; A.step(`Price ${p}: ${x ? `selling raises the balance to ${c}` : 'selling does not help'}, ${y ? `buying is better than before: ${s}` : 'keep the old share value'}.`, A.arr('prices', P, { hl: { [i]: x ? 'ok' : 'cur' } }), A.vars({ cash: c, share: s })); }); A.step(`Largest profit ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two trades', '[7,1,5,3,6,4]', () => run([7, 1, 5, 3, 6, 4]));
A.scenario('Only falling', '[7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
""",
        ),
        dict(
            name='Greedy daily gains',
            idea='With unlimited trades, collect every positive day-to-day rise.',
            approach=r"""
**Greedy.** Any profitable run from a valley to a peak equals the sum of its daily increases. So add
`prices[i] - prices[i-1]` whenever it is positive.

* Time: **O(n)** — one comparison per neighbouring pair of days.
* Space: **O(1)** — a running total.
""",
            code=r"""
class BestTimeToBuyAndSellStockII {
public:
    int maxProfit(const std::vector<int>& prices) {
        int profit = 0;
        for (int i = 1; i < std::ssize(prices); ++i) {
            profit += std::max(0, prices[i] - prices[i - 1]);
        }
        return profit;
    }
};
""",
            trace=r"""
function run(p) {
  let profit = 0;
  A.step('With unlimited trades, every rise from one day to the next can be collected.', A.arr('prices', p), A.vars({ profit }));
  for (let i = 1; i < p.length; i++) {
    const d = p[i] - p[i - 1];
    if (d > 0) { profit += d; A.step(`From ${p[i - 1]} to ${p[i]} the price rises by ${d}. Collect it: profit is now ${profit}.`, A.arr('prices', p, { hl: { [i - 1]: 'sel', [i]: 'ok' } }), A.vars({ gain: '+' + d, profit })); }
    else A.step(`From ${p[i - 1]} to ${p[i]} the price does not rise, so we skip this day.`, A.arr('prices', p, { hl: { [i - 1]: 'dim', [i]: 'bad' } }), A.vars({ gain: 0, profit }));
  }
  A.step(`Total profit is ${profit}.`, A.arr('prices', p), A.text('Result', profit, 'ok'));
}
A.scenario('Two separate trades', 'prices = [7,1,5,3,6,4]', () => run([7, 1, 5, 3, 6, 4]));
A.scenario('Steady climb', 'prices = [1,2,3,4,5]', () => run([1, 2, 3, 4, 5]));
A.scenario('Edge: only falling', 'prices = [7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
""",
        ),
    ],
)
