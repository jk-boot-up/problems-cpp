"""2861. Maximum Number of Alloys"""

PROBLEM = dict(
    num=2861,
    slug='maximum-number-of-alloys',
    title='Maximum Number of Alloys',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Machine `i` needs `composition[i][j]` units of metal `j` per alloy. `stock[j]` units are available, more cost `cost[j]` each. All alloys must come from a single machine. Return the largest number for a total price of at most `budget`.

**Example**
```
composition = [[1,1,1],[1,1,10]], stock = [0,0,0], cost = [1,2,3], budget = 15   → 2
composition = [[1,1,1],[1,1,10]], stock = [0,0,100], cost = [1,2,3], budget = 15 → 5
```

**Constraints**
* `1 <= n, k <= 100`, `budget, stock[j] <= 10^8`
""",
    test=r"""
static MaximumAlloys solution;

TEST(examples) {
    expectEqual(2, solution.maxNumberOfAlloys(3, 2, 15, {{1, 1, 1}, {1, 1, 10}}, {0, 0, 0}, {1, 2, 3}));
    expectEqual(5, solution.maxNumberOfAlloys(3, 2, 15, {{1, 1, 1}, {1, 1, 10}}, {0, 0, 100}, {1, 2, 3}));
    expectEqual(2, solution.maxNumberOfAlloys(2, 3, 10, {{2, 1}, {1, 2}, {1, 1}}, {1, 1}, {5, 5}));
    expectEqual(0, solution.maxNumberOfAlloys(1, 1, 0, {{1}}, {0}, {1}));
}
""",
    versions=[
        dict(
            name='Use up the stock, then divide',
            idea='Sort the metals by when their stock runs out; between two such points the price per alloy is constant.',
            approach=r"""
**Piecewise linear price.** Metal `j` is free for the first `stock / need` alloys. Sort the metals by this number. After a metal runs out, each further alloy costs `need · cost` more. Walk through the segments and see how far the budget reaches.

* Time: **O(k · n log n)** — sorting per machine.
* Space: **O(n)** — the sorted order.
""",
            code=r"""
class MaximumAlloys {
public:
    int maxNumberOfAlloys(int n, int /* k */, int budget, const std::vector<std::vector<int>>& composition,
                          const std::vector<int>& stock, const std::vector<int>& cost) {
        long long best = 0;
        for (const std::vector<int>& need : composition) {
            std::vector<int> order(n);
            std::iota(order.begin(), order.end(), 0);
            auto lasts = [&](int metal) { return stock[metal] / need[metal]; };  // alloys until the stock runs out
            std::sort(order.begin(), order.end(), [&](int a, int b) { return lasts(a) < lasts(b); });
            long long rate = 0, fixed = 0;  // price for x alloys: rate * x - fixed
            long long reachable = 0;
            for (int i = 0; i < n; ++i) {
                int j = order[i];
                rate += static_cast<long long>(need[j]) * cost[j];
                fixed += static_cast<long long>(stock[j]) * cost[j];
                long long x = (budget + fixed) / rate, runsOut = i + 1 < n ? lasts(order[i + 1]) : LLONG_MAX;
                reachable = std::max<long long>(lasts(j), std::min(x, runsOut));
                if (x <= runsOut) break;
            }
            best = std::max(best, reachable);
        }
        return static_cast<int>(best);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(B, C, S, K) {
  let b = 0; A.step('Each metal is free until its stock runs out.', C.map((c, i) => A.arr(`machine ${i} needs`, c)), A.arr('stock', S), A.arr('cost', K)); C.forEach((c, i) => { const f = c.map((q, j) => Math.floor(S[j] / q)), o = c.map((_, j) => j).sort((x, y) => f[x] - f[y]); let r = 0, F = 0, g = 0; A.step(`Machine ${i}: the stock is enough for ${f.join(', ')} alloys.`, A.arr('free alloys per metal', f)); for (let t = 0; t < o.length; t++) { const j = o[t]; r += c[j] * K[j]; F += S[j] * K[j]; const x = Math.floor((B + F) / r), e = t + 1 < o.length ? f[o[t + 1]] : Infinity; g = Math.max(f[j], Math.min(x, e)); A.step(`Metal ${j} has to be bought: x alloys cost ${r}x${F ? ` − ${F}` : ''}. The budget reaches ${x}${x > e ? `, but at ${e} the next metal runs out` : ''}.`, A.arr('free alloys per metal', f, { hl: { [j]: 'cur' } }), A.vars({ reachable: g })); if (x <= e) break; } b = Math.max(b, g); }); A.step(`${b} alloys.`, A.text('Result', b, 'ok'));
}
A.scenario('A large stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3]));
A.scenario('Some of everything', 'budget 10', () => run(10, [[2, 1], [1, 2]], [4, 3], [2, 1]));
""",
        ),
        dict(
            name='Search the number per machine',
            idea='The price for x alloys grows with x, so search the largest affordable number for each machine.',
            approach=r"""
**Binary search on the answer.** For `x` alloys, metal `j` costs `max(0, x · need - stock) · cost`. At most `stock + budget` alloys are possible, since each needs at least one unit of the first metal. Start the search for each machine at the best number so far.

* Time: **O(k · n · log V)** — `V` is at most 2 · 10^8.
* Space: **O(1)**
""",
            code=r"""
class MaximumAlloys {
public:
    int maxNumberOfAlloys(int n, int /* k */, int budget, const std::vector<std::vector<int>>& composition,
                          const std::vector<int>& stock, const std::vector<int>& cost) {
        int best = 0;
        for (const std::vector<int>& machine : composition) {
            int lo = best, hi = stock.front() + budget;
            while (lo < hi) {
                int alloys = lo + (hi - lo + 1) / 2;
                long long price = 0;
                for (int j = 0; j < n && price <= budget; ++j) {
                    long long missing = static_cast<long long>(alloys) * machine[j] - stock[j];
                    price += std::max(0LL, missing) * cost[j];
                }
                if (price <= budget) lo = alloys;
                else hi = alloys - 1;
            }
            best = lo;
        }
        return best;
    }
};
""",
            trace=r"""
function run(B, C, S, K) {
  let b = 0; A.step(`Budget ${B}. Find the best machine.`, C.map((c, i) => A.arr(`machine ${i} needs`, c)), A.arr('stock', S), A.arr('cost', K)); C.forEach((c, i) => { let l = b, h = S[0] + B; while (l < h) { const x = Math.floor((l + h + 1) / 2), y = c.map((q, j) => Math.max(0, q * x - S[j])), p = y.reduce((t, q, j) => t + q * K[j], 0), o = p <= B; A.step(`Machine ${i}, ${x} alloys: price ${p}. ${o ? 'Affordable.' : 'Too expensive.'}`, A.arr(`machine ${i} needs`, c), A.arr('units to buy', y, { hl: Object.fromEntries(y.map((q, j) => [j, q ? (o ? 'cur' : 'bad') : 'ok'])) }), A.vars({ low: l, high: h })); if (o) l = x; else h = x - 1; } A.step(l > b ? `Machine ${i} makes ${l} alloys: the best so far.` : `Machine ${i} is not better than ${b}.`, A.vars({ best: l })); b = l; }); A.step(`${b} alloys.`, A.text('Result', b, 'ok'));
}
A.scenario('Nothing in stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 0], [1, 2, 3]));
A.scenario('A large stock', 'budget 15', () => run(15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3]));
""",
        ),
    ],
)
