"""1723. Find Minimum Time to Finish All Jobs"""

PROBLEM = dict(
    num=1723,
    slug='find-minimum-time-to-finish-all-jobs',
    title='Find Minimum Time to Finish All Jobs',
    diff='Hard',
    topic='Bit Manipulation',
    spec=r"""
Assign each job to exactly one of `k` workers. Return the smallest possible maximum working time of a worker.

**Example**
```
[3,2,3], k = 3     → 3
[1,2,4,7,8], k = 2 → 11   (1+2+8 and 4+7)
```

**Constraints**
* `1 <= k <= n <= 12`
""",
    test=r"""
static FinishAllJobs solution;

TEST(examples) {
    expectEqual(3, solution.minimumTimeRequired({3, 2, 3}, 3));
    expectEqual(11, solution.minimumTimeRequired({1, 2, 4, 7, 8}, 2));
    expectEqual(10, solution.minimumTimeRequired({10}, 1));
    expectEqual(12, solution.minimumTimeRequired({5, 5, 4, 4, 4}, 2));
}
""",
    versions=[
        dict(
            name='Assign job by job',
            idea='Give each job to every worker and stop when the time is not better than the best one.',
            approach=r"""
**Backtracking with a bound.** Long jobs first. A worker with the same time as an earlier one brings nothing new. Ways that already reach the best known time are cut off.

* Time: **O(k^n)** — in the worst case; the bounds remove most of it.
* Space: **O(n + k)** — recursion depth and times.
""",
            code=r"""
class FinishAllJobs {
    int best = 0;

public:
    int minimumTimeRequired(const std::vector<int>& jobs, int k) {
        std::vector<int> sorted = jobs;
        std::sort(sorted.begin(), sorted.end());
        best = INT_MAX;
        std::vector<int> time(k);
        assign(sorted, static_cast<int>(sorted.size()) - 1, time, 0);
        return best;
    }

private:
    void assign(const std::vector<int>& jobs, int i, std::vector<int>& time, int max) {
        if (max >= best) return;
        if (i < 0) {
            best = max;
            return;
        }
        for (int w = 0; w < std::ssize(time); ++w) {
            bool sameAsBefore = false;
            for (int p = 0; p < w; ++p) sameAsBefore |= time[p] == time[w];
            if (sameAsBefore) continue;
            time[w] += jobs[i];
            assign(jobs, i - 1, time, std::max(max, time[w]));
            time[w] -= jobs[i];
        }
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(J, k) {
  const j = J.slice().sort((a, b) => b - a), T = new Array(k).fill(0); let b = Infinity; A.step('Longest jobs first.', A.arr('jobs', j), A.arr('workers', T)); const f = (i, m) => { if (i === j.length) { b = m; A.step(`All jobs are assigned: new best time ${m}.`, A.arr('workers', T, { hl: Object.fromEntries(T.map((x, w) => [w, 'ok'])) }), A.vars({ best: b })); return; } for (let w = 0; w < k; w++) { if (T.indexOf(T[w]) < w) continue; T[w] += j[i]; const n = Math.max(m, T[w]), c = n >= b; A.step(`Job ${j[i]} to worker ${w}${c ? `: ${n} is not better than ${b}, stop` : ''}.`, A.arr('jobs', j, { hl: { [i]: 'cur' } }), A.arr('workers', T, { hl: { [w]: c ? 'bad' : 'cur' } }), A.vars({ best: b === Infinity ? '–' : b })); if (!c) f(i + 1, n); T[w] -= j[i]; } }; f(0, 0); A.step(`Best time ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two workers', 'k = 2', () => run([1, 2, 4, 7, 8], 2));
A.scenario('One job each', 'k = 3', () => run([3, 2, 3], 3));
""",
        ),
        dict(
            name="Split off one worker's jobs",
            idea='For each set of jobs, the last worker takes some subset and the others share the rest.',
            approach=r"""
**DP over subsets.** `time[mask]` is the best maximum for the jobs in `mask` with the workers so far. One more worker takes a subset `mine` of `mask`; the result is the larger one of `sum[mine]` and `time[mask - mine]` before. `(mine - 1) & mask` goes through all subsets. Going through the masks downwards allows one single table.

* Time: **O(k · 3^n)** — each job is outside, with this worker, or with the others.
* Space: **O(2^n)** — sums and times.
""",
            code=r"""
class FinishAllJobs {
public:
    int minimumTimeRequired(const std::vector<int>& jobs, int k) {
        int all = 1 << static_cast<int>(jobs.size());
        std::vector<int> sum(all);
        for (int mask = 1; mask < all; ++mask) {
            int low = std::countr_zero(static_cast<unsigned>(mask));
            sum[mask] = sum[mask & (mask - 1)] + jobs[low];
        }
        std::vector<int> time = sum;  // one worker does everything
        for (int worker = 2; worker <= k; ++worker) {
            for (int mask = all - 1; mask > 0; --mask)
                for (int mine = mask; mine > 0; mine = (mine - 1) & mask)
                    time[mask] = std::min(time[mask], std::max(sum[mine], time[mask ^ mine]));
        }
        return time[all - 1];
    }
};
""",
            trace=r"""
function run(J, k) {
  const n = J.length, F = 1 << n, N = m => J.filter((_, i) => (m >> i) & 1), S = [...Array(F).keys()].map(m => N(m).reduce((a, b) => a + b, 0)); let T = S.slice(); const lab = m => (m ? N(m).join('+') : '–'), V = h => A.map('best time per set', Object.fromEntries([...Array(F).keys()].slice(1).map(m => [J.map((x, i) => ((m >> i) & 1 ? x : '·')).join(' '), T[m]])), { hl: h }), K = m => J.map((x, i) => ((m >> i) & 1 ? x : '·')).join(' '); A.step('One worker needs the sum of every set.', A.arr('jobs', J), V()); for (let w = 2; w <= k; w++) { for (let m = F - 1; m; m--) { let y = 0; for (let s = m; s; s = (s - 1) & m) { const c = Math.max(S[s], T[m ^ s]); if (c < T[m]) { T[m] = c; y = s; } } if (N(m).length > 1) A.step(y ? `${w} workers, jobs ${lab(m)}: the last one takes ${lab(y)}, the others ${lab(m ^ y)}. Time ${T[m]}.` : `${w} workers, jobs ${lab(m)}: no improvement, time ${T[m]}.`, A.arr('jobs', J, { hl: Object.fromEntries(J.map((_, i) => [i, (y >> i) & 1 ? 'alt' : (m >> i) & 1 ? 'ok' : ''])) }), V(K(m))); } } A.step(`Best time ${T[F - 1]}.`, A.text('Result', T[F - 1], 'ok'));
}
A.scenario('One job each', 'k = 3', () => run([3, 2, 3], 3));
A.scenario('Two workers', 'k = 2', () => run([1, 4, 7, 8], 2));
""",
        ),
    ],
)
