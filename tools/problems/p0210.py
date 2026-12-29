"""210. Course Schedule II"""

PROBLEM = dict(
    num=210,
    slug='course-schedule-ii',
    title='Course Schedule II',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Same setup as Course Schedule: `prerequisites[i] = [a, b]` means `b` before `a`. Return **an ordering** of all courses that respects
every prerequisite, or an empty array if impossible. Any valid order is accepted.

**Example 1**
```
Input:  numCourses = 2, prerequisites = [[1,0]]
Output: [0,1]
```

**Example 2**
```
Input:  numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
Output: [0,1,2,3] or [0,2,1,3]
```

**Constraints**
* `1 <= numCourses <= 2000`; pairs are unique.
""",
    test=r"""
static CourseScheduleII solution;

static void assertValid(int n, const std::vector<std::vector<int>>& pre, const std::vector<int>& order) {
    expectEqual(n, std::ssize(order));
    std::vector<int> pos(n);
    for (int i = 0; i < n; ++i) pos[order[i]] = i;
    for (const std::vector<int>& p : pre) expectTrue(pos[p[1]] < pos[p[0]]);
}

TEST(diamond) {
    std::vector<std::vector<int>> pre = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
    assertValid(4, pre, solution.findOrder(4, pre));
}

TEST(cycle) { expectEqual({}, solution.findOrder(2, {{1, 0}, {0, 1}})); }

TEST(single) { expectEqual({0}, solution.findOrder(1, {})); }
""",
    versions=[
        dict(
            name='Depth-first search',
            idea='A course is finished after all of its requirements, so write it down when its call ends.',
            approach=r"""
**Post-order.** Each course calls all courses it needs, and is appended afterwards. Three states detect cycles: not visited, in progress, done. Reaching a course that is in progress means a circle, so no order exists.

* Time: **O(V + E)** — each course and each requirement once.
* Space: **O(V + E)** — lists, states and recursion depth.
""",
            code=r"""
class CourseScheduleII {
    std::vector<std::vector<int>> needs;
    std::vector<int> state;  // 0 = new, 1 = in progress, 2 = done
    std::vector<int> order;
    int taken = 0;

public:
    std::vector<int> findOrder(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        needs = {};
        for (int i = 0; i < numCourses; ++i) needs.emplace_back();
        for (const std::vector<int>& p : prerequisites) needs[p[0]].push_back(p[1]);
        state = std::vector<int>(numCourses);
        order = std::vector<int>(numCourses);
        taken = 0;
        for (int c = 0; c < numCourses; ++c)
            if (!finish(c)) return {};
        return order;
    }

private:
    bool finish(int course) {
        if (state[course] > 0) return state[course] == 2;
        state[course] = 1;
        for (int need : needs[course])
            if (!finish(need)) return false;
        state[course] = 2;
        order[taken++] = course;
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, E) {
  const S = {}, O = [], N = [...Array(n).keys()].map(i => ({ id: i })), G = E.map(([a, b]) => [a, b]), V = () => [A.graph('course → requirement', N, G, { directed: true, hl: { ...S } }), A.arr('order', O, { noIdx: true })]; A.step('Each arrow leads to a required course.', V()); const f = c => { if (S[c]) { A.step(S[c] === 'ok' ? `Course ${c} is already done.` : `Course ${c} is still in progress: a circle.`, V()); return S[c] === 'ok'; } S[c] = 'cur'; A.step(`Begin course ${c}: first all requirements.`, V()); for (const [a, b] of E) if (a === c && !f(b)) return false; S[c] = 'ok'; O.push(c); A.step(`Everything for ${c} is done: write it down.`, V()); return true; }; for (let c = 0; c < n; c++) if (!S[c] && !f(c)) { A.step('There is no order.', A.text('Result', '[]', 'bad')); return; } A.step('All courses are ordered.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two ways to the last course', '4 courses', () => run(4, [[1, 0], [2, 0], [3, 1], [3, 2]]));
A.scenario('Circle', '3 courses', () => run(3, [[0, 1], [1, 2], [2, 0]]));
""",
        ),
        dict(
            name="Kahn's topological sort",
            idea="Kahn's algorithm produces a valid order directly: the order in which courses become ready.",
            approach=r"""
**Kahn's algorithm, recording the order.** Repeatedly take a course with in-degree 0, append it to the answer, and decrement its
dependants. If fewer than `numCourses` were taken, there is a cycle: return `[]`.

* Time: **O(V + E)** — each course and edge is processed once.
* Space: **O(V + E)** — adjacency lists, in-degrees, the queue.
""",
            code=r"""
class CourseScheduleII {
public:
    std::vector<int> findOrder(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        std::vector<std::vector<int>> next(numCourses);
        std::vector<int> indegree(numCourses);
        for (const std::vector<int>& p : prerequisites) {
            next[p[1]].push_back(p[0]);
            ++indegree[p[0]];
        }
        std::queue<int> queue;
        for (int c = 0; c < numCourses; ++c)
            if (indegree[c] == 0) queue.push(c);
        std::vector<int> order(numCourses);
        int taken = 0;
        while (!queue.empty()) {
            int c = queue.front();
            queue.pop();
            order[taken++] = c;
            for (int d : next[c]) {
                if (--indegree[d] == 0) queue.push(d);
            }
        }
        return taken == numCourses ? order : std::vector<int>{};
    }
};
""",
            trace=r"""
function run(n, pre) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i, label: i })), edges = pre.map(([a, b]) => [b, a]);
  const indeg = new Array(n).fill(0), next = [...Array(n)].map(() => []);
  pre.forEach(([a, b]) => { next[b].push(a); indeg[a]++; });
  const q = [], order = [], done = {}; for (let i = 0; i < n; i++) if (!indeg[i]) q.push(i);
  A.step('Courses with no prerequisites are ready. The order in which courses become ready is a valid schedule.', A.graph('courses', nodes, edges, { directed: true }), A.arr('in-degree', indeg), A.arr('ready', q));
  while (q.length) {
    const c = q.shift(); order.push(c); done[c] = 'ok';
    next[c].forEach(d => { if (--indeg[d] === 0) q.push(d); });
    A.step(`Take ${c}; its dependants lose a prerequisite.`, A.graph('courses', nodes, edges, { directed: true, hl: { ...done, [c]: 'cur' } }), A.arr('in-degree', indeg), A.arr('ready', q), A.arr('order', order, { hl: { [order.length - 1]: 'ok' } }));
  }
  A.step(order.length === n ? `Order: [${order}].` : 'A cycle blocks some courses, so the answer is [].', A.text('Result', JSON.stringify(order.length === n ? order : []), order.length === n ? 'ok' : 'bad'));
}
A.scenario('Diamond', 'n = 4, [[1,0],[2,0],[3,1],[3,2]]', () => run(4, [[1, 0], [2, 0], [3, 1], [3, 2]]));
A.scenario('Six courses', 'n = 6, [[2,0],[2,1],[3,2],[4,2],[5,3],[5,4]]', () => run(6, [[2, 0], [2, 1], [3, 2], [4, 2], [5, 3], [5, 4]]));
""",
        ),
    ],
)
