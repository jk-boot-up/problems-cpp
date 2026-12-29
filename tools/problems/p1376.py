"""1376. Time Needed to Inform All Employees"""

PROBLEM = dict(
    num=1376,
    slug='time-needed-to-inform-all-employees',
    title='Time Needed to Inform All Employees',
    diff='Medium',
    topic='Tree',
    spec=r"""
A company has `n` employees; `manager[i]` is the direct manager of `i` (`-1` for the head, `headID`). Starting with the head, each manager
needs `informTime[i]` minutes to tell all direct reports, who then pass it on. Return the minutes until everyone knows.

**Example**
```
n = 6, headID = 2, manager = [2,2,-1,2,2,2], informTime = [0,0,1,0,0,0] → 1
n = 7, headID = 6, manager = [1,2,3,4,5,6,-1], informTime = [0,6,5,4,3,2,1] → 21
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static TimeToInform solution;

TEST(examples) {
    expectEqual(0, solution.numOfMinutes(1, 0, lvalue(std::vector<int>{-1}), lvalue(std::vector<int>{0})));
    expectEqual(1, solution.numOfMinutes(6, 2, lvalue(std::vector<int>{2, 2, -1, 2, 2, 2}),
                                         lvalue(std::vector<int>{0, 0, 1, 0, 0, 0})));
    expectEqual(21, solution.numOfMinutes(7, 6, lvalue(std::vector<int>{1, 2, 3, 4, 5, 6, -1}),
                                          lvalue(std::vector<int>{0, 6, 5, 4, 3, 2, 1})));
    expectEqual(
        3, solution.numOfMinutes(4, 0, lvalue(std::vector<int>{-1, 0, 0, 1}), lvalue(std::vector<int>{1, 2, 5, 0})));
}

TEST(longChain) {
    int n = 100'000;
    std::vector<int> manager(n);
    std::vector<int> inform(n);
    for (int i = 0; i < n; ++i) {
        manager[i] = i - 1;
        inform[i] = 1;
    }
    expectEqual(n - 1, solution.numOfMinutes(n, 0, manager, inform));
}
""",
    versions=[
        dict(
            name='BFS down the management tree',
            idea='The company is a tree rooted at the head; the answer is the slowest root-to-leaf chain of inform times.',
            approach=r"""
**Tree paths.** Build child lists from `manager` (as linked arrays, so no per-node lists). Traverse from the head with a queue, carrying the
time at which each employee hears the news: a child hears at `time[parent] + informTime[parent]`. The answer is the latest time. Iteration
avoids deep recursion on a 10⁵-long chain.

* Time: **O(n)** — every employee enters the queue once.
* Space: **O(n)** — the lists of direct reports and the queue.
""",
            code=r"""
class TimeToInform {
public:
    int numOfMinutes(int n, int headID, const std::vector<int>& manager, const std::vector<int>& informTime) {
        std::vector<int> firstChild(n);
        std::vector<int> nextSibling(n);
        std::vector<int> time(n);
        std::fill(firstChild.begin(), firstChild.end(), -1);
        for (int i = 0; i < n; ++i)
            if (manager[i] != -1) {
                nextSibling[i] = firstChild[manager[i]];
                firstChild[manager[i]] = i;
            }
        std::queue<int> queue;
        queue.push(headID);
        int best = 0;
        while (!queue.empty()) {
            int p = queue.front();
            queue.pop();
            best = std::max(best, time[p]);
            for (int c = firstChild[p]; c != -1; c = nextSibling[c]) {
                time[c] = time[p] + informTime[p];
                queue.push(c);
            }
        }
        return best;
    }
};
""",
            test=r"""
static TimeToInform solution;

TEST(examples) {
    expectEqual(0, solution.numOfMinutes(1, 0, {-1}, {0}));
    expectEqual(1, solution.numOfMinutes(6, 2, {2, 2, -1, 2, 2, 2}, {0, 0, 1, 0, 0, 0}));
    expectEqual(21, solution.numOfMinutes(7, 6, {1, 2, 3, 4, 5, 6, -1}, {0, 6, 5, 4, 3, 2, 1}));
    expectEqual(3, solution.numOfMinutes(4, 0, {-1, 0, 0, 1}, {1, 2, 5, 0}));
}

TEST(longChain) {
    int n = 100'000;
    std::vector<int> manager(n);
    std::vector<int> inform(n);
    for (int i = 0; i < n; ++i) {
        manager[i] = i - 1;
        inform[i] = 1;
    }
    expectEqual(n - 1, solution.numOfMinutes(n, 0, manager, inform));
}
""",
            trace=r"""
function run(n, head, manager, inform) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i, label: `${i}` })), edges = manager.map((m, i) => (m >= 0 ? [m, i, inform[m] + 'm'] : null)).filter(Boolean);
  const kids = p => manager.map((m, i) => (m === p ? i : -1)).filter(i => i >= 0), time = new Array(n).fill(null), hl = {};
  time[head] = 0; let q = [head], best = 0;
  A.step(`The head, ${head}, knows at minute 0. Edge labels show how long each manager takes to inform their reports.`, A.graph('company', nodes, edges, { directed: true, hl: { [head]: 'cur' } }));
  while (q.length) {
    const next = [];
    q.forEach(p => { best = Math.max(best, time[p]); hl[p] = 'ok'; kids(p).forEach(c => { time[c] = time[p] + inform[p]; next.push(c); }); });
    if (next.length) A.step(`Next to hear: ${next.map(c => `${c} at minute ${time[c]}`).join(', ')}.`, A.graph('company', nodes, edges, { directed: true, hl: { ...hl, ...Object.fromEntries(next.map(c => [c, 'cur'])) } }), A.arr('time heard', time.map(t => (t === null ? '·' : t))));
    q = next;
  }
  A.step(`The last employee hears at minute ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two levels', 'head 0', () => run(6, 0, [-1, 0, 0, 1, 1, 2], [3, 2, 4, 0, 0, 0]));
A.scenario('Chain', 'head 3', () => run(4, 3, [1, 2, 3, -1], [0, 1, 2, 3]));
""",
        ),
        dict(
            name='Climb up to the head',
            idea='Add the times on the way up and store them, so that no way is walked again.',
            approach=r"""
**Reuse the input arrays.** For each employee, the first walk adds the times of all managers above. The second walk stores for every person on the way when their own team is informed, and removes the link to the manager. Later walks end there. The answer is the latest time of all.

* Time: **O(n)** — each link is walked at most twice.
* Space: **O(1)** — the input arrays are overwritten.
""",
            code=r"""
class TimeToInform {
public:
    int numOfMinutes(int n, int /* headID */, std::vector<int>& manager, std::vector<int>& informTime) {
        int latest = 0;
        for (int i = 0; i < n; ++i) {
            int time = 0;
            for (int p = i; manager[p] >= 0; p = manager[p]) time += informTime[manager[p]];
            latest = std::max(latest, time);
            for (int p = i; manager[p] >= 0;) {
                int above = manager[p], timeAbove = time - informTime[above];
                informTime[p] += time;
                manager[p] = -1;
                time = timeAbove;
                p = above;
            }
        }
        return latest;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(M, T) {
  M = M.slice(); T = T.slice(); let b = 0; const V = h => [A.arr('manager', M, { hl: h }), A.arr('time', T, { hl: h })]; A.step('time[i]: minutes that i needs to inform the own team.', V({})); for (let i = 0; i < M.length; i++) { let t = 0; const P = [i]; for (let p = i; M[p] >= 0; p = M[p]) { t += T[M[p]]; P.push(M[p]); } b = Math.max(b, t); A.step(P.length > 1 ? `Employee ${i}: the way ${P.join('→')} takes ${t} minute${t === 1 ? '' : 's'}.` : `${i} is the head or already finished.`, V(Object.fromEntries(P.map((p, k) => [p, k ? 'sel' : 'cur']))), A.vars({ latest: b })); if (P.length < 2) continue; for (let p = i; M[p] >= 0; ) { const a = M[p], u = t - T[a]; T[p] += t; M[p] = -1; t = u; p = a; } A.step('Store the times on this way and remove the links.', V(Object.fromEntries(P.slice(0, -1).map(p => [p, 'ok']))), A.vars({ latest: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Chain', 'head 3', () => run([1, 2, 3, -1], [0, 1, 2, 3]));
A.scenario('Two levels', 'head 0', () => run([-1, 0, 0, 1, 1, 2], [3, 2, 4, 0, 0, 0]));
""",
        ),
    ],
)
