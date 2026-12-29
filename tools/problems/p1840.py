"""1840. Maximum Building Height"""

PROBLEM = dict(
    num=1840,
    slug='maximum-building-height',
    title='Maximum Building Height',
    diff='Hard',
    topic='Sorting',
    spec=r"""
Buildings `1 … n` stand in a row. Building 1 has height 0, neighbouring heights differ by at most 1, and `restrictions[i] = [id, maxHeight]` limits single buildings. Return the largest possible height of the tallest building.

**Example**
```
n = 5, restrictions = [[2,1],[4,1]]                 → 2
n = 6, restrictions = []                            → 5
n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]   → 5
```

**Constraints**
* `2 <= n <= 10^9`, up to `10^5` restrictions
""",
    test=r"""
static MaximumBuildingHeight solution;

TEST(examples) {
    expectEqual(2, solution.maxBuilding(5, {{2, 1}, {4, 1}}));
    expectEqual(5, solution.maxBuilding(6, {}));
    expectEqual(5, solution.maxBuilding(10, {{5, 3}, {2, 5}, {7, 4}, {10, 3}}));
    expectEqual(999999999, solution.maxBuilding(1000000000, {}));
}
""",
    versions=[
        dict(
            name='Compare all limits with each other',
            idea='The real limit of a building is the smallest value of any limit plus the distance to it.',
            approach=r"""
**Direct formula.** For every restricted building, take the minimum of `height + distance` over all restrictions. Then compute the peaks between neighbours in the sorted order.

* Time: **O(r²)** — all pairs of the `r` restrictions.
* Space: **O(r)** — the real limits.
""",
            code=r"""
class MaximumBuildingHeight {
public:
    int maxBuilding(int n, const std::vector<std::vector<int>>& restrictions) {
        std::vector<std::vector<int>> limits = restrictions;
        limits.push_back({1, 0});
        std::stable_sort(limits.begin(), limits.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int best = 0, lastId = 1, lastHeight = 0;
        for (const std::vector<int>& a : limits) {
            int height = a[1];
            for (const std::vector<int>& b : limits) height = std::min(height, b[1] + std::abs(a[0] - b[0]));
            best = std::max(best, (height + lastHeight + a[0] - lastId) / 2);
            lastId = a[0];
            lastHeight = height;
        }
        return std::max(best, lastHeight + n - lastId);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, R) {
  const l = [[1, 0], ...R].sort((a, b) => a[0] - b[0]), L = l.map(x => `${x[0]}: ${x[1]}`), H = []; let b = 0; A.step('Compute the real limit of each building from all others.', A.arr('building: limit', L, { noIdx: true })); l.forEach((a, i) => { const c = l.map(x => x[1] + Math.abs(x[0] - a[0])), h = Math.min(...c); H.push(h); const p = i ? Math.floor((h + H[i - 1] + a[0] - l[i - 1][0]) / 2) : 0; b = Math.max(b, p); A.step(`Building ${a[0]}: min(${c.join(', ')}) = ${h}.${i ? ` Peak before it: ${p}.` : ''}`, A.arr('building: limit', L, { noIdx: true, hl: { [i]: 'cur', [c.indexOf(h)]: 'ok' } }), A.arr('real limit', H, { noIdx: true }), A.vars({ best: b })); }); const e = H.at(-1) + n - l.at(-1)[0]; b = Math.max(b, e); A.step(`Behind the last limit: up to ${e}.`, A.vars({ best: b })); A.step(`Tallest building: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four limits', 'n = 10', () => run(10, [[5, 3], [2, 5], [7, 4], [10, 3]]));
""",
        ),
        dict(
            name='Two passes over the limits',
            idea='Tighten each limit by its neighbours from both sides; the peak lies between two limits.',
            approach=r"""
**Only restricted buildings matter.** Add `[1, 0]`, sort by id. From left to right, a limit is at most the previous one plus the distance; then the same from right to left. Now all limits can be reached at the same time. Between two of them with distance `d`, heights rise from both sides and meet at `(h1 + h2 + d) / 2`. Behind the last limit, the height rises until building `n`.

* Time: **O(r log r)** — sorting `r` restrictions.
* Space: **O(r)** — the sorted list.
""",
            code=r"""
class MaximumBuildingHeight {
public:
    int maxBuilding(int n, const std::vector<std::vector<int>>& restrictions) {
        int r = std::ssize(restrictions) + 1;
        std::vector<std::vector<int>> limit(r);
        limit[0] = {1, 0};
        for (int i = 1; i < r; ++i) limit[i] = restrictions[i - 1];
        std::stable_sort(limit.begin(), limit.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        for (int i = 1; i < r; ++i)
            limit[i][1] = std::min(limit[i][1], limit[i - 1][1] + limit[i][0] - limit[i - 1][0]);
        int best = limit[r - 1][1] + n - limit[r - 1][0];
        for (int i = r - 2; i >= 0; --i) {
            int distance = limit[i + 1][0] - limit[i][0];
            limit[i][1] = std::min(limit[i][1], limit[i + 1][1] + distance);
            best = std::max(best, (limit[i][1] + limit[i + 1][1] + distance) / 2);
        }
        return best;
    }
};
""",
            trace=r"""
function run(n, R) {
  const l = [[1, 0], ...R.map(x => x.slice())].sort((a, b) => a[0] - b[0]), V = h => A.arr('building: limit', l.map(x => `${x[0]}: ${x[1]}`), { noIdx: true, hl: h }); A.step('Sort the limits. Building 1 has height 0.', V({ 0: 'ok' }), A.vars({ n })); for (let i = 1; i < l.length; i++) { const m = l[i - 1][1] + l[i][0] - l[i - 1][0], c = m < l[i][1]; if (c) l[i][1] = m; A.step(`From the left, building ${l[i][0]} can reach ${m}: ${c ? 'lower the limit' : 'the limit stays'}.`, V({ [i - 1]: 'alt', [i]: c ? 'cur' : 'ok' })); } const e = l.at(-1); let b = e[1] + n - e[0]; A.step(`Behind the last limit, the height can rise to ${b}.`, V({ [l.length - 1]: 'cur' }), A.vars({ best: b })); for (let i = l.length - 2; i >= 0; i--) { const d = l[i + 1][0] - l[i][0], m = l[i + 1][1] + d, c = m < l[i][1]; if (c) l[i][1] = m; const p = Math.floor((l[i][1] + l[i + 1][1] + d) / 2); b = Math.max(b, p); A.step(`From the right, building ${l[i][0]} can have ${l[i][1]}. Peak up to building ${l[i + 1][0]}: (${l[i][1]} + ${l[i + 1][1]} + ${d}) / 2 = ${p}.`, V({ [i]: 'cur', [i + 1]: 'alt' }), A.vars({ best: b })); } A.step(`Tallest building: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four limits', 'n = 10', () => run(10, [[5, 3], [2, 5], [7, 4], [10, 3]]));
A.scenario('Low limits', 'n = 5', () => run(5, [[2, 1], [4, 1]]));
""",
        ),
    ],
)
