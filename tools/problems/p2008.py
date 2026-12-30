"""2008. Maximum Earnings From Taxi"""

PROBLEM = dict(
    num=2008,
    slug='maximum-earnings-from-taxi',
    title='Maximum Earnings From Taxi',
    diff='Medium',
    topic='1D DP',
    spec=r"""
A taxi drives from point 1 to `n` without turning back. Ride `[start, end, tip]` pays `end - start + tip`. Only one passenger at a time is possible, but one may get in where another gets out. Return the largest earnings.

**Example**
```
n = 5, [[2,5,4],[1,5,1]]                                            → 7
n = 20, [[1,6,1],[3,10,2],[10,12,3],[11,12,2],[12,15,2],[13,18,1]] → 20
```

**Constraints**
* `n <= 10^5`, up to `3 * 10^4` rides
""",
    test=r"""
static TaxiEarnings solution;

TEST(examples) {
    expectEqual(7LL, solution.maxTaxiEarnings(5, {{2, 5, 4}, {1, 5, 1}}));
    expectEqual(20LL, solution.maxTaxiEarnings(
                          20, {{1, 6, 1}, {3, 10, 2}, {10, 12, 3}, {11, 12, 2}, {12, 15, 2}, {13, 18, 1}}));
    expectEqual(6LL, solution.maxTaxiEarnings(4, {{1, 2, 1}, {2, 4, 2}, {1, 4, 1}}));
}
""",
    versions=[
        dict(
            name='Sort rides and binary search',
            idea='Treat it as weighted interval scheduling, independent of the length of the road.',
            approach=r"""
**Weighted intervals.** Sort the rides by end. For each ride, find by binary search how many rides end at or before its start, and choose between taking and skipping it.

* Time: **O(r log r)** — sorting and one search per ride.
* Space: **O(r)** — the table.
""",
            code=r"""
class TaxiEarnings {
public:
    long long maxTaxiEarnings(int /* n */, const std::vector<std::vector<int>>& rides) {
        std::vector<std::vector<int>> r = rides;
        std::sort(r.begin(), r.end(), [](const auto& a, const auto& b) { return a[1] < b[1]; });
        std::vector<long long> best(r.size() + 1);
        for (int i = 0; i < std::ssize(r); ++i) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (r[mid][1] <= r[i][0]) lo = mid + 1;
                else hi = mid;
            }
            best[i + 1] = std::max(best[i], best[lo] + r[i][1] - r[i][0] + r[i][2]);
        }
        return best.back();
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(R) {
  const r = R.slice().sort((a, b) => a[1] - b[1]), b = [0], L = r.map(x => `${x[0]}→${x[1]}: ${x[1] - x[0] + x[2]}`); A.step('Sort the rides by their end.', A.arr('rides', L, { noIdx: true })); r.forEach((x, i) => { const p = r.slice(0, i).filter(y => y[1] <= x[0]).length, v = b[p] + x[1] - x[0] + x[2], w = v > b[i]; b.push(Math.max(b[i], v)); A.step(`Ride ${L[i]}: ${p} ride${p === 1 ? '' : 's'} end in time, ${b[p]} + ${x[1] - x[0] + x[2]} = ${v}. ${w ? 'Take it.' : 'Skip it.'}`, A.arr('rides', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(p).keys()].map(k => [k, 'sel'])), [i]: w ? 'ok' : 'cur' } }), A.arr('best', b, { hl: { [p]: 'alt', [i + 1]: 'cur' } })); }); A.step(`Largest earnings: ${b.at(-1)}.`, A.text('Result', b.at(-1), 'ok'));
}
A.scenario('Six rides', 'n = 20', () => run([[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]]));
""",
        ),
        dict(
            name='DP over the road',
            idea='At each point, either drive on empty or finish the best ride that ends here.',
            approach=r"""
**Group rides by end.** `best[p]` is the most money that can be made up to point `p`. It is at least `best[p - 1]`. Each ride ending at `p` offers `best[start] + pay`.

* Time: **O(n + r)** — points and rides once.
* Space: **O(n + r)** — the array and the grouped rides.
""",
            code=r"""
class TaxiEarnings {
public:
    long long maxTaxiEarnings(int n, const std::vector<std::vector<int>>& rides) {
        std::vector<std::vector<std::vector<int>>> ending(n + 1);
        for (const std::vector<int>& r : rides) ending[r[1]].push_back(r);
        std::vector<long long> best(n + 1);
        for (int p = 1; p <= n; ++p) {
            best[p] = best[p - 1];
            for (const std::vector<int>& r : ending[p]) best[p] = std::max(best[p], best[r[0]] + p - r[0] + r[2]);
        }
        return best[n];
    }
};
""",
            trace=r"""
function run(n, R) {
  const b = new Array(n + 1).fill(0), L = R.map(r => `${r[0]}→${r[1]}: ${r[1] - r[0] + r[2]}`); A.step('Each ride with its pay. best[p] is the most money up to point p.', A.arr('rides', L, { noIdx: true }), A.arr('best', b)); for (let p = 1; p <= n; p++) { b[p] = b[p - 1]; const E = R.map((r, i) => i).filter(i => R[i][1] === p); if (!E.length) { if (p === 1 || p === n || R.some(r => r[1] === p + 1)) A.step(`No ride ends at ${p}: keep ${b[p]}.`, A.arr('rides', L, { noIdx: true }), A.arr('best', b, { hl: { [p]: 'cur' } })); continue; } let w = -1; E.forEach(i => { const v = b[R[i][0]] + p - R[i][0] + R[i][2]; if (v > b[p]) { b[p] = v; w = i; } }); A.step(w >= 0 ? `Point ${p}: ride ${L[w]} on top of best[${R[w][0]}] = ${b[R[w][0]]} gives ${b[p]}.` : `Point ${p}: no ride ending here is better.`, A.arr('rides', L, { noIdx: true, hl: { ...Object.fromEntries(E.map(i => [i, 'sel'])), ...(w >= 0 ? { [w]: 'ok' } : {}) } }), A.arr('best', b, { hl: { [p]: 'cur', ...(w >= 0 ? { [R[w][0]]: 'ok' } : {}) } })); } A.step(`Largest earnings: ${b[n]}.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Two rides in a row', 'n = 7', () => run(7, [[1, 3, 1], [2, 6, 2], [3, 5, 4], [5, 7, 1]]));
A.scenario('One ride is best', 'n = 5', () => run(5, [[2, 5, 4], [1, 5, 1]]));
""",
        ),
    ],
)
