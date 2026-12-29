"""857. Minimum Cost to Hire K Workers"""

PROBLEM = dict(
    num=857,
    slug='minimum-cost-to-hire-k-workers',
    title='Minimum Cost to Hire K Workers',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Hire exactly `k` workers. Everyone must be paid in proportion to their quality within the group and at least the own minimum wage. Return the smallest total cost.

**Example**
```
quality = [10,20,5], wage = [70,50,30], k = 2       → 105.0
quality = [3,1,10,10,1], wage = [4,8,2,2,7], k = 3  → 30.66667
```

**Constraints**
* `1 <= k <= n <= 10^4`
""",
    test=r"""
static MinCostToHireWorkers solution;

TEST(examples) {
    expectNear(105.0, solution.mincostToHireWorkers({10, 20, 5}, {70, 50, 30}, 2), 1e-5);
    expectNear(30.66667, solution.mincostToHireWorkers({3, 1, 10, 10, 1}, {4, 8, 2, 2, 7}, 3), 1e-5);
    expectNear(7.0, solution.mincostToHireWorkers({4}, {7}, 1), 1e-5);
}
""",
    versions=[
        dict(
            name='Try every worker as the rate',
            idea='For each rate, collect the workers who accept it and add up the cheapest ones.',
            approach=r"""
**Direct solution.** With the rate of worker `i`, everyone whose minimum wage is reached is available. Sort their qualities and take the `k` smallest.

* Time: **O(n² log n)** — sorting for every rate.
* Space: **O(n)** — the available qualities.
""",
            code=r"""
class MinCostToHireWorkers {
public:
    double mincostToHireWorkers(const std::vector<int>& quality, const std::vector<int>& wage, int k) {
        double best = std::numeric_limits<double>::max();
        for (int i = 0; i < std::ssize(quality); ++i) {
            std::vector<int> available;
            for (int j = 0; j < std::ssize(quality); ++j)
                if (static_cast<long long>(wage[j]) * quality[i] <= static_cast<long long>(wage[i]) * quality[j])
                    available.push_back(quality[j]);
            if (std::ssize(available) < k) continue;
            std::sort(available.begin(), available.end());
            int sum = 0;
            for (int j = 0; j < k; ++j) sum += available[j];
            best = std::min(best, static_cast<double>(sum) * wage[i] / quality[i]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(q, w, k) {
  let b = Infinity; const L = q.map((x, i) => `q ${x}, wage ${w[i]}`); A.step('Let each worker set the rate.', A.arr('workers', L, { noIdx: true })); q.forEach((x, i) => { const ok = q.map((y, j) => w[j] * x <= w[i] * y), a = q.filter((_, j) => ok[j]).sort((m, n) => m - n); let t; if (a.length < k) t = `only ${a.length} accept it`; else { const s = a.slice(0, k).reduce((m, n) => m + n), c = s * w[i] / x; b = Math.min(b, c); t = `the ${k} smallest qualities sum to ${s}, cost ${c.toFixed(2)}`; } A.step(`Rate ${(w[i] / x).toFixed(2)}: ${t}.`, A.arr('workers', L, { noIdx: true, hl: { ...Object.fromEntries(ok.map((o, j) => [j, o ? 'ok' : 'bad'])), [i]: 'cur' } }), A.arr('available qualities', a, { noIdx: true }), A.vars({ best: b === Infinity ? '–' : b.toFixed(2) })); }); A.step(`Smallest cost: ${b.toFixed(5)}.`, A.text('Result', b.toFixed(5), 'ok'));
}
A.scenario('Two of three workers', 'k = 2', () => run([10, 20, 5], [70, 50, 30], 2));
""",
        ),
        dict(
            name='Sort by wage ratio, heap of qualities',
            idea='The worker with the highest wage per quality sets the rate; keep the k smallest qualities below it.',
            approach=r"""
**One rate for the group.** The rate per unit of quality is the largest `wage / quality` in the group. Sort by this ratio. With worker `i` as the maximum, choose the `k` smallest qualities among those up to `i`: a max-heap drops the largest one. The cost is the sum of qualities times the ratio.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.
""",
            code=r"""
class MinCostToHireWorkers {
public:
    double mincostToHireWorkers(const std::vector<int>& quality, const std::vector<int>& wage, int k) {
        std::vector<int> order(quality.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) {
            return static_cast<double>(wage[a]) / quality[a] < static_cast<double>(wage[b]) / quality[b];
        });
        std::priority_queue<int> largest;
        double best = std::numeric_limits<double>::max();
        int sum = 0;
        for (int i : order) {
            largest.push(quality[i]);
            sum += quality[i];
            if (std::ssize(largest) > k) {
                sum -= largest.top();
                largest.pop();
            }
            if (std::ssize(largest) == k) best = std::min(best, sum * (static_cast<double>(wage[i]) / quality[i]));
        }
        return best;
    }
};
""",
            trace=r"""
function run(q, w, k) {
  const o = q.map((_, i) => i).sort((a, b) => w[a] / q[a] - w[b] / q[b]), L = o.map(i => `q ${q[i]}, rate ${(w[i] / q[i]).toFixed(2)}`); let h = [], b = Infinity; A.step('Sort the workers by wage per quality.', A.arr('workers', L, { noIdx: true })); o.forEach((i, p) => { h.push(q[i]); h.sort((x, y) => y - x); const d = h.length > k ? h.shift() : null, s = h.reduce((x, y) => x + y, 0), r = w[i] / q[i]; let t = `Rate ${r.toFixed(2)}: ${d !== null ? `drop the largest quality ${d}. ` : ''}`; if (h.length === k) { const c = s * r, z = c < b - 1e-9; b = Math.min(b, c); t += `${s} × ${r.toFixed(2)} = ${c.toFixed(2)}${z ? ', cheapest so far' : ''}.`; } else t += 'not enough workers yet.'; A.step(t, A.arr('workers', L, { noIdx: true, hl: { [p]: 'cur' } }), A.arr('chosen qualities', h, { noIdx: true }), A.vars({ sum: s, best: b === Infinity ? '–' : b.toFixed(2) })); }); A.step(`Smallest cost: ${b.toFixed(5)}.`, A.text('Result', b.toFixed(5), 'ok'));
}
A.scenario('Two of three workers', 'k = 2', () => run([10, 20, 5], [70, 50, 30], 2));
A.scenario('Three of five workers', 'k = 3', () => run([3, 1, 10, 10, 1], [4, 8, 2, 2, 7], 3));
""",
        ),
    ],
)
