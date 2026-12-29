"""309. Best Time to Buy and Sell Stock with Cooldown"""

PROBLEM = dict(
    num=309,
    slug='best-time-to-buy-and-sell-stock-with-cooldown',
    title='Best Time to Buy and Sell Stock with Cooldown',
    diff='Medium',
    topic='1D DP',
    spec=r"""
You may trade as many times as you like, holding at most one share, but after selling you must wait one day (cooldown) before buying
again. Return the maximum profit.

**Example**
```
[1,2,3,0,2] → 3   (buy, sell, cooldown, buy, sell)
[1]         → 0
```

**Constraints**
* `1 <= prices.length <= 5000`
""",
    test=r"""
static StockWithCooldown solution;

TEST(examples) {
    expectEqual(3, solution.maxProfit({1, 2, 3, 0, 2}));
    expectEqual(0, solution.maxProfit({1}));
    expectEqual(3, solution.maxProfit({2, 1, 4}));
}
""",
    versions=[
        dict(
            name='Recursion over the days',
            idea='On each day, trade or wait, and skip one day after a sale.',
            approach=r"""
**Two states.** With a share in hand, sell it and continue the day after tomorrow, or keep it. Without one, buy or wait. The same day with the same state is examined many times.

* Time: **O(2ⁿ)** — two choices per day.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class StockWithCooldown {
public:
    int maxProfit(const std::vector<int>& prices) { return best(prices, 0, false); }

private:
    int best(const std::vector<int>& prices, int day, bool share) {
        if (day >= std::ssize(prices)) return 0;
        int wait = best(prices, day + 1, share);
        int trade = share ? prices[day] + best(prices, day + 2, false) : -prices[day] + best(prices, day + 1, true);
        return std::max(wait, trade);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(P) {
  const n = P.length; let c = 0; A.step('Decide day by day.', A.arr('prices', P)); const f = (d, s) => { c++; if (d >= n) return [0, []]; const [w, W] = f(d + 1, s), [y, Y] = s ? f(d + 2, false) : f(d + 1, true), t = (s ? P[d] : -P[d]) + y, o = t > w, r = o ? [t, [[d, s ? 'sell' : 'buy'], ...Y]] : [w, W]; if (d >= n - 3 || d === 0) A.step(`Day ${d} ${s ? 'with' : 'without'} a share: waiting brings ${w}, ${s ? 'selling' : 'buying'} brings ${t}. Best ${r[0]}.`, A.arr('prices', P, { range: [d, n - 1], hl: { [d]: 'cur', ...Object.fromEntries(r[1].map(([k, a]) => [k, a === 'buy' ? 'sel' : 'ok'])) } }), A.vars({ calls: c })); return r; }; const [v, L] = f(0, false); A.step(L.length ? `Best plan: ${L.map(([d, a]) => `${a} on day ${d}`).join(', ')}.` : 'It is best not to trade.', A.arr('prices', P, { hl: Object.fromEntries(L.map(([d, a]) => [d, a === 'buy' ? 'sel' : 'ok'])) })); A.step(`Largest profit ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Two trades with a pause', '[1,2,3,0,2]', () => run([1, 2, 3, 0, 2]));
A.scenario('One trade', '[2,1,4]', () => run([2, 1, 4]));
""",
        ),
        dict(
            name='Three-state machine',
            idea='Three states per day: holding a share, just sold (cooling down), or resting free to buy.',
            approach=r"""
**State machine.** `hold = max(hold, rest - p)` (buy only from rest), `sold = hold + p` (sell today), `rest = max(rest, prevSold)`
(yesterday's sale finishes its cooldown). Use the previous day's values for all three.

* Time: **O(n)** — one pass.
* Space: **O(1)** — three numbers.
""",
            code=r"""
class StockWithCooldown {
public:
    int maxProfit(const std::vector<int>& prices) {
        int hold = INT_MIN, sold = 0, rest = 0;
        for (int p : prices) {
            int prevSold = sold;
            sold = hold + p;
            hold = std::max(hold, rest - p);
            rest = std::max(rest, prevSold);
        }
        return std::max(sold, rest);
    }
};
""",
            trace=r"""
function run(p) {
  let hold = -Infinity, sold = 0, rest = 0;
  const f = v => (v === -Infinity ? '−∞' : v);
  A.step('Three running balances: holding a share, just sold (cooling down), or resting and free to buy.', A.arr('prices', p), A.vars({ hold: '−∞', sold, rest }));
  p.forEach((x, i) => {
    const ps = sold; sold = hold + x; hold = Math.max(hold, rest - x); rest = Math.max(rest, ps);
    A.step(`Day ${i} (${x}): sell from hold → ${f(sold)}; buy from rest → hold ${f(hold)}; yesterday's sale finishes cooling → rest ${rest}.`, A.arr('prices', p, { hl: { [i]: 'cur' } }), A.vars({ hold: f(hold), sold: f(sold), rest }));
  });
  A.step(`Best profit: ${Math.max(sold, rest)}.`, A.text('Result', Math.max(sold, rest), 'ok'));
}
A.scenario('Classic', 'prices = [1,2,3,0,2]', () => run([1, 2, 3, 0, 2]));
""",
        ),
    ],
)
