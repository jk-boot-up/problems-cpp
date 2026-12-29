"""1383. Maximum Performance of a Team"""

PROBLEM = dict(
    num=1383,
    slug='maximum-performance-of-a-team',
    title='Maximum Performance of a Team',
    diff='Hard',
    topic='Heap',
    spec=r"""
Choose at most `k` of `n` engineers. The performance is the sum of their speeds times the lowest efficiency among them. Return the largest performance modulo `10^9 + 7`.

**Example**
```
speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2]
k = 2 → 60   (speeds 10 and 5, efficiency 4)
k = 3 → 68
```

**Constraints**
* `1 <= k <= n <= 10^5`
""",
    test=r"""
static MaxTeamPerformance solution;

TEST(examples) {
    expectEqual(60, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 2));
    expectEqual(68, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 3));
    expectEqual(72, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 4));
}
""",
    versions=[
        dict(
            name='Collect candidates per minimum',
            idea='For each engineer as the minimum, sort the speeds of all who are at least as efficient.',
            approach=r"""
**Direct solution.** For the efficiency of engineer `i`, everybody with at least this value is allowed. Take the `k` highest speeds among them.

* Time: **O(n² log n)** — a sort per engineer.
* Space: **O(n)** — the candidates.
""",
            code=r"""
class MaxTeamPerformance {
public:
    int maxPerformance(int n, const std::vector<int>& speed, const std::vector<int>& efficiency, int k) {
        long long best = 0;
        for (int i = 0; i < n; ++i) {
            std::vector<int> speeds;
            for (int j = 0; j < n; ++j)
                if (efficiency[j] >= efficiency[i]) speeds.push_back(speed[j]);
            std::sort(speeds.begin(), speeds.end(), std::greater<>());
            long long sum = 0;
            for (int j = 0; j < std::min(k, static_cast<int>(speeds.size())); ++j) sum += speeds[j];
            best = std::max(best, sum * efficiency[i]);
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, e, k) {
  let b = 0; A.step('Let each engineer have the lowest efficiency.', A.arr('speed', s), A.arr('efficiency', e)); e.forEach((x, i) => { const c = s.map((_, j) => j).filter(j => e[j] >= x).sort((p, q) => s[q] - s[p]).slice(0, k), t = c.reduce((p, j) => p + s[j], 0); b = Math.max(b, t * x); A.step(`Efficiency ${x} or more: best speeds ${c.map(j => s[j]).join(', ')}, ${t} × ${x} = ${t * x}.`, A.arr('speed', s, { hl: Object.fromEntries(c.map(j => [j, 'ok'])) }), A.arr('efficiency', e, { hl: { ...Object.fromEntries(e.map((y, j) => [j, y >= x ? 'sel' : ''])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Best performance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Teams of two', 'k = 2', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2));
""",
        ),
        dict(
            name='Fix the lowest efficiency',
            idea='Take the engineers by falling efficiency and keep the k fastest so far.',
            approach=r"""
**Sort by efficiency.** Going down, the current engineer has the lowest efficiency of all seen so far. The best team with this minimum has the `k` largest speeds among them, kept in a min-heap whose smallest speed is dropped when it gets too large. Compare with full `long long` values and reduce only at the end.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
""",
            code=r"""
class MaxTeamPerformance {
public:
    int maxPerformance(int n, const std::vector<int>& speed, const std::vector<int>& efficiency, int k) {
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return efficiency[b] < efficiency[a]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> team;
        long long sum = 0, best = 0;
        for (int i : order) {
            team.push(speed[i]);
            sum += speed[i];
            if (std::ssize(team) > k) {
                sum -= team.top();
                team.pop();
            }
            best = std::max(best, sum * efficiency[i]);
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(s, e, k) {
  const o = s.map((_, i) => i).sort((a, b) => e[b] - e[a]), L = o.map(i => `speed ${s[i]}, eff. ${e[i]}`), h = []; let b = 0; A.step('Sort by falling efficiency.', A.arr('engineers', L, { noIdx: true })); o.forEach((i, p) => { h.push(s[i]); h.sort((x, y) => x - y); const d = h.length > k ? h.shift() : null, t = h.reduce((x, y) => x + y, 0), v = t * e[i], w = v > b; b = Math.max(b, v); A.step(`Lowest efficiency ${e[i]}: ${d !== null ? `drop speed ${d}. ` : ''}${t} × ${e[i]} = ${v}${w ? ', new best' : ''}.`, A.arr('engineers', L, { noIdx: true, hl: { [p]: 'cur' } }), A.arr('fastest speeds', h, { noIdx: true }), A.vars({ best: b })); }); A.step(`Best performance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Teams of two', 'k = 2', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2));
A.scenario('Teams of three', 'k = 3', () => run([2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 3));
""",
        ),
    ],
)
