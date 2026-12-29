"""207. Course Schedule"""

PROBLEM = dict(
    num=207,
    slug='course-schedule',
    title='Course Schedule',
    diff='Medium',
    topic='Graph General',
    spec=r"""
There are `numCourses` courses `0..numCourses-1`. `prerequisites[i] = [a, b]` means you must take `b` before `a`. Return `true` if
it is possible to finish all courses.

**Example 1**
```
Input:  numCourses = 2, prerequisites = [[1,0]]
Output: true
```

**Example 2**
```
Input:  numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: false   (a cycle)
```

**Constraints**
* `1 <= numCourses <= 2000`; `0 <= prerequisites.length <= 5000`; pairs are unique.
""",
    test=r"""
static CourseSchedule solution;

TEST(possible) {
    expectTrue(solution.canFinish(2, {{1, 0}}));
    expectTrue(solution.canFinish(4, {{1, 0}, {2, 0}, {3, 1}, {3, 2}}));
}

TEST(cycle) {
    expectFalse(solution.canFinish(2, {{1, 0}, {0, 1}}));
    expectFalse(solution.canFinish(3, {{0, 1}, {1, 2}, {2, 0}}));
}

TEST(noPrerequisites) { expectTrue(solution.canFinish(3, {})); }
""",
    versions=[
        dict(
            name='DFS cycle detection',
            idea='Colour courses white, grey (on the current DFS path) and black (done); reaching a grey course means a cycle.',
            approach=r"""
**Three-colour DFS.** Start a DFS from every unvisited course. Mark it grey on entry and black on exit. An edge into a grey course
closes a cycle.

* Time: **O(V + E)** — each course and edge is explored once.
* Space: **O(V + E)** — the adjacency lists and the recursion stack.
""",
            code=r"""
class CourseSchedule {
    std::vector<std::vector<int>> next;
    std::vector<int> state;  // 0 = unvisited, 1 = on the current path, 2 = done

public:
    bool canFinish(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        next = {};
        for (int i = 0; i < numCourses; ++i) next.emplace_back();
        for (const std::vector<int>& p : prerequisites) next[p[1]].push_back(p[0]);
        state = std::vector<int>(numCourses);
        for (int c = 0; c < numCourses; ++c) {
            if (hasCycle(c)) return false;
        }
        return true;
    }

private:
    bool hasCycle(int c) {
        if (state[c] == 1) return true;
        if (state[c] == 2) return false;
        state[c] = 1;
        for (int d : next[c]) {
            if (hasCycle(d)) return true;
        }
        state[c] = 2;
        return false;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, pre) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i, label: i })), edges = pre.map(([a, b]) => [b, a]);
  const next = [...Array(n)].map(() => []); pre.forEach(([a, b]) => next[b].push(a));
  const st = new Array(n).fill(0), cls = () => Object.fromEntries(st.map((s, i) => [i, s === 1 ? 'cur' : s === 2 ? 'ok' : '']));
  let cyc = false;
  const dfs = c => {
    if (st[c] === 1) { cyc = true; A.step(`Reached ${c}, which is still on the current path (orange). That is a cycle.`, A.graph('courses', nodes, edges, { directed: true, hl: { ...cls(), [c]: 'bad' } })); return true; }
    if (st[c] === 2) return false;
    st[c] = 1; A.step(`Enter ${c}: mark it as on the current path.`, A.graph('courses', nodes, edges, { directed: true, hl: cls() }));
    for (const d of next[c]) if (dfs(d)) return true;
    st[c] = 2; A.step(`Leave ${c}: everything after it is cycle-free, so mark it done.`, A.graph('courses', nodes, edges, { directed: true, hl: cls() }));
    return false;
  };
  for (let c = 0; c < n && !cyc; c++) dfs(c);
  A.step(cyc ? 'There is a cycle, so the courses cannot all be finished.' : 'No cycle, so all courses can be finished.', A.text('Result', String(!cyc), cyc ? 'bad' : 'ok'));
}
A.scenario('Cycle (impossible)', 'n = 4, [[1,0],[2,1],[3,2],[1,3]]', () => run(4, [[1, 0], [2, 1], [3, 2], [1, 3]]));
""",
        ),
        dict(
            name="Kahn's topological sort",
            idea='Courses can all be finished exactly when the prerequisite graph has no cycle; peel off courses with no remaining prerequisites.',
            approach=r"""
**Kahn's algorithm.** Count each course's unmet prerequisites (in-degree). Queue every course with in-degree 0; when a course is
taken, decrement its dependants and queue any that reach 0. All courses are taken iff there is no cycle.

* Time: **O(V + E)** — each course and edge is processed once.
* Space: **O(V + E)** — the adjacency lists and the queue.
""",
            code=r"""
class CourseSchedule {
public:
    bool canFinish(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        std::vector<std::vector<int>> next(numCourses);
        std::vector<int> indegree(numCourses);
        for (const std::vector<int>& p : prerequisites) {
            next[p[1]].push_back(p[0]);
            ++indegree[p[0]];
        }
        std::queue<int> queue;
        for (int c = 0; c < numCourses; ++c)
            if (indegree[c] == 0) queue.push(c);
        int taken = 0;
        while (!queue.empty()) {
            int c = queue.front();
            queue.pop();
            ++taken;
            for (int d : next[c]) {
                if (--indegree[d] == 0) queue.push(d);
            }
        }
        return taken == numCourses;
    }
};
""",
            trace=r"""
function run(n, pre) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i, label: i })), edges = pre.map(([a, b]) => [b, a]);
  const indeg = new Array(n).fill(0), next = [...Array(n)].map(() => []);
  pre.forEach(([a, b]) => { next[b].push(a); indeg[a]++; });
  const q = [], done = {}; for (let i = 0; i < n; i++) if (!indeg[i]) q.push(i);
  A.step('An arrow b → a means b must come before a. In-degree counts each course’s unmet prerequisites.', A.graph('courses', nodes, edges, { directed: true }), A.arr('in-degree', indeg), A.arr('ready queue', q));
  let taken = 0;
  while (q.length) {
    const c = q.shift(); taken++; done[c] = 'ok';
    const freed = [];
    next[c].forEach(d => { if (--indeg[d] === 0) { q.push(d); freed.push(d); } });
    A.step(`Take course ${c}. ${next[c].length ? `Its dependants ${next[c].join(', ')} each lose a prerequisite${freed.length ? `; ${freed.join(', ')} ${freed.length > 1 ? 'are' : 'is'} now ready` : ''}.` : 'Nothing depends on it.'}`, A.graph('courses', nodes, edges.map(e => [...e, '', done[e[0]] ? 'ok' : '']), { directed: true, hl: { ...done, [c]: 'cur' } }), A.arr('in-degree', indeg), A.arr('ready queue', q), A.vars({ taken }));
  }
  const ok = taken === n;
  A.step(ok ? 'Every course was taken, so the schedule works.' : `Only ${taken} of ${n} courses could be taken. The rest are stuck in a cycle.`, A.graph('courses', nodes, edges, { directed: true, hl: Object.fromEntries(nodes.map(x => [x.id, done[x.id] ? 'ok' : 'bad'])) }), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Diamond (possible)', 'n = 4, [[1,0],[2,0],[3,1],[3,2]]', () => run(4, [[1, 0], [2, 0], [3, 1], [3, 2]]));
A.scenario('Cycle (impossible)', 'n = 4, [[1,0],[2,1],[3,2],[1,3]]', () => run(4, [[1, 0], [2, 1], [3, 2], [1, 3]]));
""",
        ),
    ],
)
