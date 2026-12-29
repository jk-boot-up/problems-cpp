"""121. Best Time to Buy and Sell Stock"""

PROBLEM = dict(
    num=121,
    slug='best-time-to-buy-and-sell-stock',
    title='Best Time to Buy and Sell Stock',
    diff='Easy',
    topic='Array / String',
    spec=r"""
`prices[i]` is a stock's price on day `i`. Pick **one** day to buy and a **later** day to sell to maximize profit.
Return the maximum profit, or `0` if no profitable trade exists.

**Example 1**
```
Input:  prices = [7,1,5,3,6,4]
Output: 5   (buy at 1 on day 1, sell at 6 on day 4)
```

**Example 2**
```
Input:  prices = [7,6,4,3,1]
Output: 0
```

**Constraints**
* `1 <= prices.length <= 10^5`
* `0 <= prices[i] <= 10^4`
""",
    test=r"""
static BestTimeToBuyAndSellStock solution;

TEST(example1) { expectEqual(5, solution.maxProfit({7, 1, 5, 3, 6, 4})); }

TEST(decreasingPrices) { expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1})); }

TEST(singleDay) { expectEqual(0, solution.maxProfit({3})); }
""",
    versions=[
        dict(
            name='Brute force',
            idea='Try every buy day with every later sell day and keep the best difference.',
            approach=r"""
**All pairs.** For every `i < j`, compute `prices[j] - prices[i]` and keep the maximum.

* Time: **O(n²)** — about n²/2 pairs.
* Space: **O(1)** — a running best.
""",
            code=r"""
class BestTimeToBuyAndSellStock {
public:
    int maxProfit(const std::vector<int>& prices) {
        int best = 0;
        for (int i = 0; i < std::ssize(prices); ++i) {
            for (int j = i + 1; j < std::ssize(prices); ++j) {
                best = std::max(best, prices[j] - prices[i]);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(p) {
  let best = 0, pairs = 0;
  A.step('Try every buy day i with every later sell day j.', A.arr('prices', p), A.vars({ best, pairsChecked: pairs }));
  for (let i = 0; i < p.length; i++) for (let j = i + 1; j < p.length; j++) {
    pairs++;
    const pr = p[j] - p[i], nb = pr > best;
    if (nb) best = pr;
    A.step(`Buy at ${p[i]}, sell at ${p[j]}: profit ${pr}.${nb ? ' New best.' : ''}`, A.arr('prices', p, { ptr: [[i, 'buy'], [j, 'sell']], hl: { [i]: 'sel', [j]: nb ? 'ok' : 'cur' } }), A.vars({ best, pairsChecked: pairs }));
  }
  A.step(`Checked ${pairs} pairs. That count grows with the square of the number of days. The best profit is ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Small market', 'prices = [7,1,5,3,6]', () => run([7, 1, 5, 3, 6]));
""",
        ),
        dict(
            name='One pass, running minimum',
            idea="Track the lowest price so far; selling today earns today's price minus that minimum.",
            approach=r"""
**One pass with a running minimum.** For each day, the best sale today uses the cheapest price seen before it.
Keep `minPrice` and `best = max(best, price - minPrice)`.

* Time: **O(n)** — each day is visited once.
* Space: **O(1)** — two numbers: the minimum so far and the best profit.
""",
            code=r"""
class BestTimeToBuyAndSellStock {
public:
    int maxProfit(const std::vector<int>& prices) {
        int minPrice = INT_MAX, best = 0;
        for (int p : prices) {
            minPrice = std::min(minPrice, p);
            best = std::max(best, p - minPrice);
        }
        return best;
    }
};
""",
            trace=r"""
function run(p) {
  let minI = 0, best = 0, bi = -1, bj = -1;
  A.step('Walk through the days and remember the cheapest day so far. Selling today would earn today’s price minus that minimum.', A.arr('prices', p), A.vars({ minPrice: '∞', best }));
  p.forEach((x, i) => {
    if (i === 0 || x < p[minI]) { minI = i; A.step(`Day ${i}: price ${x} is the cheapest so far. Remember it as the buy day.`, A.arr('prices', p, { ptr: [[i, 'today'], [minI, 'min']], hl: { [i]: 'sel' } }), A.vars({ minPrice: p[minI], best })); return; }
    const prof = x - p[minI], better = prof > best;
    if (better) { best = prof; bi = minI; bj = i; }
    A.step(`Day ${i}: buying at ${p[minI]} and selling at ${x} earns ${prof}. ${better ? 'That is a new best.' : `The best stays ${best}.`}`, A.arr('prices', p, { ptr: [[i, 'today'], [minI, 'min']], hl: { [minI]: 'sel', [i]: better ? 'ok' : 'cur' } }), A.vars({ minPrice: p[minI], best }));
  });
  A.step(best > 0 ? `The maximum profit is ${best}: buy on day ${bi}, sell on day ${bj}.` : 'Prices never rise after a low, so no trade makes money. The answer is 0.', A.arr('prices', p, { hl: best > 0 ? { [bi]: 'sel', [bj]: 'ok' } : {} }), A.text('Result', best, 'ok'));
}
A.scenario('Dip then rise', 'prices = [7,1,5,3,6,4]', () => run([7, 1, 5, 3, 6, 4]));
A.scenario('Edge: falling prices', 'prices = [7,6,4,3,1]', () => run([7, 6, 4, 3, 1]));
""",
        ),
    ],
)
