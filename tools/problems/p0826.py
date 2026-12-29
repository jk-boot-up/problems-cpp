"""826. Most Profit Assigning Work"""

PROBLEM = dict(
    num=826,
    slug='most-profit-assigning-work',
    title='Most Profit Assigning Work',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Job `i` has `difficulty[i]` and `profit[i]`. A worker can do one job whose difficulty is at most their ability `worker[j]`; the same job can be done by several workers. Return the largest total profit.

**Example**
```
difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7] → 100
difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]        → 0
```

**Constraints**
* up to `10^4` jobs and workers, values up to `10^5`
""",
    test=r"""
static MostProfitAssignment solution;

TEST(examples) {
    expectEqual(100, solution.maxProfitAssignment({2, 4, 6, 8, 10}, {10, 20, 30, 40, 50}, {4, 5, 6, 7}));
    expectEqual(0, solution.maxProfitAssignment({85, 47, 57}, {24, 66, 99}, {40, 25, 25}));
    expectEqual(120, solution.maxProfitAssignment({5, 3, 5}, {10, 60, 20}, {9, 4, 2}));
}
""",
    versions=[
        dict(
            name='Sort jobs and workers',
            idea='Go through the workers by rising ability and add the jobs they can do.',
            approach=r"""
**Two pointers.** For a stronger worker, all jobs of the weaker ones stay possible. The job pointer only moves forward and keeps the best profit so far.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.
""",
            code=r"""
class MostProfitAssignment {
public:
    int maxProfitAssignment(const std::vector<int>& difficulty, const std::vector<int>& profit,
                            const std::vector<int>& worker) {
        int n = std::ssize(profit), total = 0, best = 0, next = 0;
        std::vector<std::vector<int>> jobs(n);
        for (int i = 0; i < n; ++i) jobs[i] = {difficulty[i], profit[i]};
        std::stable_sort(jobs.begin(), jobs.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> abilities = worker;
        std::sort(abilities.begin(), abilities.end());
        for (int w : abilities) {
            while (next < n && jobs[next][0] <= w) best = std::max(best, jobs[next++][1]);
            total += best;
        }
        return total;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(D, P, W) {
  const J = D.map((d, i) => [d, P[i]]).sort((a, b) => a[0] - b[0]), w = W.slice().sort((a, b) => a - b), L = J.map(j => j.join(' → ')); let k = 0, b = 0, t = 0; A.step('Sort the jobs (difficulty → profit) and the workers.', A.arr('jobs', L, { noIdx: true }), A.arr('worker', w)); w.forEach((x, i) => { const o = k; while (k < J.length && J[k][0] <= x) b = Math.max(b, J[k++][1]); t += b; A.step(`Ability ${x}: ${k - o ? `${k - o} more job${k - o > 1 ? 's' : ''}` : 'no more jobs'}, best profit ${b}.`, A.arr('jobs', L, { noIdx: true, hl: Object.fromEntries([...Array(k).keys()].map(j => [j, J[j][1] === b ? 'ok' : 'sel'])) }), A.arr('worker', w, { hl: { [i]: 'cur' } }), A.vars({ total: t })); }); A.step(`Total profit ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('An easy job pays best', '3 jobs, 3 workers', () => run([5, 3, 6], [10, 60, 20], [9, 4, 2]));
""",
        ),
        dict(
            name='Best profit for each ability',
            idea='A table tells for every ability the most profitable job that is not too difficult.',
            approach=r"""
**Prefix maximum.** Workers do not compete for jobs, so each takes the best one they can do. `best[d]` first holds the highest profit of the jobs with difficulty exactly `d`; the running maximum turns it into "at most `d`".

* Time: **O(n + m + V)** — `V` is the largest ability.
* Space: **O(V)** — the table.
""",
            code=r"""
class MostProfitAssignment {
public:
    int maxProfitAssignment(const std::vector<int>& difficulty, const std::vector<int>& profit,
                            const std::vector<int>& worker) {
        int max = 0;
        for (int w : worker) max = std::max(max, w);
        std::vector<int> best(max + 1);
        for (int i = 0; i < std::ssize(profit); ++i)
            if (difficulty[i] <= max) best[difficulty[i]] = std::max(best[difficulty[i]], profit[i]);
        for (int d = 1; d <= max; ++d) best[d] = std::max(best[d], best[d - 1]);
        int total = 0;
        for (int w : worker) total += best[w];
        return total;
    }
};
""",
            trace=r"""
function run(D, P, W) {
  const m = Math.max(...W), B = new Array(m + 1).fill(0); A.step('Jobs and workers.', A.arr('difficulty', D), A.arr('profit', P), A.arr('worker', W)); D.forEach((d, i) => { if (d <= m) B[d] = Math.max(B[d], P[i]); }); A.step(`Enter the profit of each job at its difficulty. Jobs above ${m} are too hard for everybody.`, A.arr('best', B, { hl: Object.fromEntries(D.map(d => [d, 'cur'])) })); for (let d = 1; d <= m; d++) B[d] = Math.max(B[d], B[d - 1]); A.step('Running maximum: an easier job may pay more.', A.arr('best', B)); let t = 0; W.forEach((w, i) => { t += B[w]; A.step(`Ability ${w}: profit ${B[w]}.`, A.arr('worker', W, { hl: { [i]: 'cur' } }), A.arr('best', B, { hl: { [w]: 'ok' } }), A.vars({ total: t })); }); A.step(`Total profit ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Harder jobs pay more', '5 jobs, 4 workers', () => run([2, 4, 6, 8, 10], [10, 20, 30, 40, 50], [4, 5, 6, 7]));
A.scenario('An easy job pays best', '3 jobs, 3 workers', () => run([5, 3, 6], [10, 60, 20], [9, 4, 2]));
""",
        ),
    ],
)
