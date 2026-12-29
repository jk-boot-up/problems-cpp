"""2050. Parallel Courses III"""

PROBLEM = dict(
    num=2050,
    slug='parallel-courses-iii',
    title='Parallel Courses III',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
Course `i` takes `time[i - 1]` months. `relations[j] = [a, b]` means `a` must be finished before `b` starts. Any number of courses can run at once. Return the fewest months to finish all.

**Example**
```
n = 3, [[1,3],[2,3]], time = [3,2,5]                         → 8
n = 5, [[1,5],[2,5],[3,5],[3,4],[4,5]], time = [1,2,3,4,5]   → 12
```

**Constraints**
* `1 <= n <= 5 * 10^4`, no cycles
""",
    test=r"""
static ParallelCoursesIII solution;

TEST(examples) {
    expectEqual(8, solution.minimumTime(3, {{1, 3}, {2, 3}}, {3, 2, 5}));
    expectEqual(12, solution.minimumTime(5, {{1, 5}, {2, 5}, {3, 5}, {3, 4}, {4, 5}}, {1, 2, 3, 4, 5}));
    expectEqual(7, solution.minimumTime(1, {}, {7}));
}
""",
    versions=[
        dict(
            name='Memoized DFS',
            idea='The finish time of a course is its own time plus the latest finish of its prerequisites.',
            approach=r"""
**Ask backwards.** `finish(c)` recursively asks all prerequisites and stores the result. The answer is the largest value over all courses.

* Time: **O(n + e)** — each course is computed once.
* Space: **O(n + e)** — lists, memo and recursion.
""",
            code=r"""
class ParallelCoursesIII {
    std::vector<std::vector<int>> needs;
    std::vector<int> time;
    std::vector<int> finish_;

public:
    int minimumTime(int n, const std::vector<std::vector<int>>& relations, const std::vector<int>& time) {
        this->time = time;
        needs = {};
        for (int i = 0; i < n; ++i) needs.emplace_back();
        for (const std::vector<int>& r : relations) needs[r[1] - 1].push_back(r[0] - 1);
        finish_ = std::vector<int>(n);
        int months = 0;
        for (int i = 0; i < n; ++i) months = std::max(months, finish(i));
        return months;
    }

private:
    int finish(int c) {
        if (finish_[c] > 0) return finish_[c];
        int start = 0;
        for (int p : needs[c]) start = std::max(start, finish(p));
        return finish_[c] = start + time[c];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, R, T, pos) {
  const N = pos.map(([x, y], i) => ({ id: i + 1, x, y })), m = {}, V = hl => [A.graph('courses', N, R, { directed: true, hl: { ...Object.fromEntries(Object.keys(m).map(k => [k, 'sel'])), ...hl } }), A.map('finished at', m)]; A.step('Ask the last course when it can finish.', V({})); const f = c => { if (m[c]) return m[c]; const p = R.filter(r => r[1] === c).map(r => r[0]); if (p.length) A.step(`Course ${c} needs ${p.join(', ')} first.`, V({ [c]: 'cur' })); const s = Math.max(0, ...p.map(f)); m[c] = s + T[c - 1]; A.step(`Course ${c}: starts at ${s}, takes ${T[c - 1]}, ends at ${m[c]}.`, V({ [c]: 'ok' })); return m[c]; }; const r = Math.max(...N.map(x => x.id).reverse().map(f)); A.step(`Everything is finished after ${r} months.`, A.text('Result', r, 'ok'));
}
A.scenario('The slow way counts', '5 courses', () => run(5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5], [[60, 40], [60, 130], [60, 220], [210, 220], [360, 130]]));
""",
        ),
        dict(
            name='Topological order with finish times',
            idea='A course can start when its slowest prerequisite is finished.',
            approach=r"""
**Longest path in a DAG.** Process courses in topological order. When a course is finished at `end`, each following course cannot start before `end`; keep the maximum. A course whose last prerequisite is done goes into the queue. The latest end is the answer.

* Time: **O(n + e)** — each course and relation once.
* Space: **O(n + e)** — neighbour lists and queue.
""",
            code=r"""
class ParallelCoursesIII {
public:
    int minimumTime(int n, const std::vector<std::vector<int>>& relations, const std::vector<int>& time) {
        std::vector<std::vector<int>> next(n);
        std::vector<int> waiting(n);
        std::vector<int> start(n);
        for (const std::vector<int>& r : relations) {
            next[r[0] - 1].push_back(r[1] - 1);
            ++waiting[r[1] - 1];
        }
        std::queue<int> ready;
        for (int i = 0; i < n; ++i)
            if (waiting[i] == 0) ready.push(i);
        int months = 0;
        while (!ready.empty()) {
            int c = ready.front();
            ready.pop();
            int end = start[c] + time[c];
            months = std::max(months, end);
            for (int d : next[c]) {
                start[d] = std::max(start[d], end);
                if (--waiting[d] == 0) ready.push(d);
            }
        }
        return months;
    }
};
""",
            trace=r"""
function run(n, R, T, pos) {
  const N = pos.map(([x, y], i) => ({ id: i + 1, x, y })), w = {}, s = {}, end = {}; for (let i = 1; i <= n; i++) { w[i] = R.filter(r => r[1] === i).length; s[i] = 0; } const V = hl => [A.graph('courses', N, R, { directed: true, hl: { ...Object.fromEntries(Object.keys(end).map(k => [k, 'sel'])), ...hl } }), A.map('months needed', Object.fromEntries(T.map((t, i) => [i + 1, t]))), A.map('finished at', end)]; const q = N.map(x => x.id).filter(i => !w[i]); A.step(`Courses without prerequisites can start now: ${q.join(', ')}.`, V(Object.fromEntries(q.map(i => [i, 'cur'])))); while (q.length) { const c = q.shift(); end[c] = s[c] + T[c - 1]; const o = []; R.filter(r => r[0] === c).forEach(([, d]) => { s[d] = Math.max(s[d], end[c]); if (!--w[d]) { q.push(d); o.push(d); } }); A.step(`Course ${c} runs from month ${s[c]} to ${end[c]}.${o.length ? ` Now ${o.join(', ')} can start, at month ${o.map(d => s[d]).join(', ')}.` : ''}`, V({ [c]: 'ok' })); } const r = Math.max(...Object.values(end)); A.step(`The last course ends in month ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two prerequisites', '3 courses', () => run(3, [[1, 3], [2, 3]], [3, 2, 5], [[60, 50], [60, 180], [240, 115]]));
A.scenario('The slow way counts', '5 courses', () => run(5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5], [[60, 40], [60, 130], [60, 220], [210, 220], [360, 130]]));
""",
        ),
    ],
)
