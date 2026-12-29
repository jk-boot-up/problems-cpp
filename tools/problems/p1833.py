"""1833. Maximum Ice Cream Bars"""

PROBLEM = dict(
    num=1833,
    slug='maximum-ice-cream-bars',
    title='Maximum Ice Cream Bars',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`costs[i]` is the price of a bar. Return the largest number of bars that can be bought with `coins` coins.

**Example**
```
[1,3,2,4,1], coins = 7    → 4
[10,6,8,7,7,8], coins = 5 → 0
[1,6,3,1,2,5], coins = 20 → 6
```

**Constraints**
* `1 <= costs.length, costs[i] <= 10^5`, `1 <= coins <= 10^8`
""",
    test=r"""
static IceCreamBars solution;

TEST(examples) {
    expectEqual(4, solution.maxIceCream({1, 3, 2, 4, 1}, 7));
    expectEqual(0, solution.maxIceCream({10, 6, 8, 7, 7, 8}, 5));
    expectEqual(6, solution.maxIceCream({1, 6, 3, 1, 2, 5}, 20));
}
""",
    versions=[
        dict(
            name='Sort the prices',
            idea='Sort and buy until the money is not enough.',
            approach=r"""
**Comparison sort.** The same greedy idea; it does not depend on the size of the prices.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class IceCreamBars {
public:
    int maxIceCream(const std::vector<int>& costs, int coins) {
        std::vector<int> sorted = costs;
        std::sort(sorted.begin(), sorted.end());
        int bars = 0;
        while (bars < std::ssize(sorted) && sorted[bars] <= coins) coins -= sorted[bars++];
        return bars;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, c) {
  const s = a.slice().sort((x, y) => x - y), h = {}; let b = 0; A.step(`${c} coins are available.`, A.arr('costs', a)); A.step('Sort the prices.', A.arr('sorted', s)); while (b < s.length && s[b] <= c) { c -= s[b]; h[b] = 'ok'; A.step(`Buy for ${s[b]}, ${c} left.`, A.arr('sorted', s, { hl: h }), A.vars({ bars: ++b, coins: c })); } if (b < s.length) A.step(`${s[b]} is too expensive.`, A.arr('sorted', s, { hl: { ...h, [b]: 'bad' } })); A.step(`${b} bar${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Money runs out', 'coins = 7', () => run([1, 3, 2, 4, 1], 7));
""",
        ),
        dict(
            name='Counting sort',
            idea='Buy the cheapest bars first; count the prices instead of sorting them.',
            approach=r"""
**Greedy.** Replacing a bar by a cheaper one never hurts, so the cheapest ones are always a best choice. Count how often each price occurs. For rising prices, buy as many as possible at once: limited by the number of bars and by the coins left.

* Time: **O(n + P)** — `P` is the highest price.
* Space: **O(P)** — one counter per price.
""",
            code=r"""
class IceCreamBars {
public:
    int maxIceCream(const std::vector<int>& costs, int coins) {
        int highest = 0, bars = 0;
        for (int c : costs) highest = std::max(highest, c);
        std::vector<int> count(highest + 1);
        for (int c : costs) ++count[c];
        for (int price = 1; price <= highest && price <= coins; ++price) {
            int buy = std::min(count[price], coins / price);
            bars += buy;
            coins -= buy * price;
        }
        return bars;
    }
};
""",
            trace=r"""
function run(a, c) {
  const M = Math.max(...a), C = new Array(M + 1).fill(0); let b = 0; A.step(`${c} coins are available.`, A.arr('costs', a)); a.forEach(x => C[x]++); A.step('Count the prices.', A.arr('count', C)); for (let p = 1; p <= M; p++) { if (!C[p]) continue; const n = Math.min(C[p], Math.floor(c / p)); b += n; c -= n * p; A.step(`Price ${p}: buy ${n} of ${C[p]}, ${c} coin${c === 1 ? '' : 's'} left.`, A.arr('count', C, { hl: { [p]: n === C[p] ? 'ok' : 'bad' } }), A.vars({ bars: b, coins: c })); if (n < C[p]) break; } A.step(`${b} bar${b === 1 ? '' : 's'}.`, A.text('Result', b, b ? 'ok' : 'bad'));
}
A.scenario('Money runs out', 'coins = 7', () => run([1, 3, 2, 4, 1], 7));
A.scenario('Enough for all', 'coins = 20', () => run([1, 6, 3, 1, 2, 5], 20));
""",
        ),
    ],
)
