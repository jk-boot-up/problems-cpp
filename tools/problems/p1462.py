"""1462. Course Schedule IV"""

PROBLEM = dict(
    num=1462,
    slug='course-schedule-iv',
    title='Course Schedule IV',
    diff='Medium',
    topic='Graph',
    spec=r"""
There are `numCourses` courses. `prerequisites[i] = [a, b]` means `a` must be taken before `b`. Prerequisites are transitive. For each
query `[u, v]`, return whether `u` is a (direct or indirect) prerequisite of `v`.

**Example**
```
numCourses = 2, prerequisites = [[1,0]], queries = [[0,1],[1,0]] → [false,true]
numCourses = 3, prerequisites = [[1,2],[1,0],[2,0]], queries = [[1,0],[1,2]] → [true,true]
```

**Constraints**
* `2 <= numCourses <= 100`, no cycles, up to `10^4` queries
""",
    test=r"""
static CourseScheduleIV solution;

TEST(examples) {
    expectEqual({false, true}, solution.checkIfPrerequisite(2, {{1, 0}}, {{0, 1}, {1, 0}}));
    expectEqual({false, false}, solution.checkIfPrerequisite(2, {}, {{1, 0}, {0, 1}}));
    expectEqual({true, true}, solution.checkIfPrerequisite(3, {{1, 2}, {1, 0}, {2, 0}}, {{1, 0}, {1, 2}}));
    expectEqual({true, false}, solution.checkIfPrerequisite(4, {{0, 1}, {1, 2}, {2, 3}}, {{0, 3}, {3, 0}}));
}
""",
    versions=[
        dict(
            name='Search for each question',
            idea='Look for a way from the first to the second course every time.',
            approach=r"""
**Depth-first search.** Without preparation, equal parts of the graph are searched for many questions again. This is fine if there are only a few.

* Time: **O(q · (n + E))** — one search for each of the `q` questions; `E` can be up to `n²`.
* Space: **O(n + E)** — neighbour lists and marks.
""",
            code=r"""
class CourseScheduleIV {
public:
    std::vector<bool> checkIfPrerequisite(int numCourses, const std::vector<std::vector<int>>& prerequisites,
                                          const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<int>> later(numCourses);
        for (const std::vector<int>& p : prerequisites) later[p[0]].push_back(p[1]);
        std::vector<bool> out;
        for (const std::vector<int>& q : queries) {
            std::vector<bool> seen(numCourses);
            out.push_back(reaches(later, q[0], q[1], seen));
        }
        return out;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& later, int from, int to, std::vector<bool>& seen) {
        if (from == to) return true;
        seen[from] = true;
        for (int next : later[from])
            if (!seen[next] && reaches(later, next, to, seen)) return true;
        return false;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(P, E, Q) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), O = []; const V = h => [A.graph('courses', N, E, { directed: true, hl: h }), A.arr('answers', O, { noIdx: true })]; A.step('An arrow leads to the later course.', V({})); for (const [a, b] of Q) { const S = {}; A.step(`Must ${a} be taken before ${b}?`, V({ [a]: 'cur', [b]: 'alt' })); const f = x => { if (x === b) return true; S[x] = 'sel'; const L = E.filter(e => e[0] === x).map(e => e[1]).filter(y => !S[y]); A.step(L.length ? `From ${x}, go on to ${L.join(' and ')}.` : `${x} leads nowhere new.`, V({ ...S, [b]: 'alt', [x]: 'cur' })); return L.some(y => !S[y] && f(y)); }, r = f(a); O.push(r); A.step(r ? `${b} is reached: yes.` : `${b} is not reached: no.`, V({ ...S, [b]: r ? 'ok' : 'bad' })); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two questions', 'four courses', () => run([[40, 100], [140, 40], [140, 160], [240, 100]], [[0, 1], [0, 2], [2, 3]], [[0, 3], [1, 3]]));
""",
        ),
        dict(
            name='Transitive closure',
            idea='With at most 100 courses, precompute every reachable pair with Floyd–Warshall style closure.',
            approach=r"""
**Closure.** `reach[a][b]` starts true for direct prerequisites. For every middle course `k`, if `a` reaches `k` and `k` reaches `b`, then `a`
reaches `b`. After all `k`, each query is a lookup.

* Time: **O(n³ + q)** — three nested loops over the courses, then one lookup for each of the `q` queries.
* Space: **O(n²)** — one entry for each pair of courses.
""",
            code=r"""
class CourseScheduleIV {
public:
    std::vector<bool> checkIfPrerequisite(int numCourses, const std::vector<std::vector<int>>& prerequisites,
                                          const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<bool>> reach(numCourses, std::vector<bool>(numCourses));
        for (const std::vector<int>& p : prerequisites) reach[p[0]][p[1]] = true;
        for (int k = 0; k < numCourses; ++k)
            for (int a = 0; a < numCourses; ++a)
                if (reach[a][k])
                    for (int b = 0; b < numCourses; ++b)
                        if (reach[k][b]) reach[a][b] = true;
        std::vector<bool> out;
        for (const std::vector<int>& q : queries) out.push_back(reach[q[0]][q[1]]);
        return out;
    }
};
""",
            trace=r"""
function run(n, pre, queries) {
  const R = Array.from({ length: n }, () => new Array(n).fill(0)); pre.forEach(([a, b]) => (R[a][b] = 1));
  const nodes = [...Array(n).keys()].map(i => ({ id: i })), view = hl => A.grid('reach[a][b]', R, { hl });
  A.step('Direct prerequisites. reach[a][b] = 1 means a comes before b.', A.graph('courses', nodes, pre, { directed: true }), view({}));
  for (let k = 0; k < n; k++) {
    const added = {};
    for (let a = 0; a < n; a++) if (R[a][k]) for (let b = 0; b < n; b++) if (R[k][b] && !R[a][b]) { R[a][b] = 1; added[`${a},${b}`] = 'ok'; }
    A.step(`Through course ${k}: if a reaches ${k} and ${k} reaches b, then a reaches b. ${Object.keys(added).length ? `New: ${Object.keys(added).map(s => s.replace(',', '→')).join(', ')}.` : 'Nothing new.'}`, view(added));
  }
  const ans = queries.map(([u, v]) => !!R[u][v]);
  A.step(`Answer the queries by lookup: [${ans}].`, view(Object.fromEntries(queries.map(([u, v]) => [`${u},${v}`, R[u][v] ? 'ok' : 'bad']))), A.text('Result', `[${ans}]`, 'ok'));
}
A.scenario('Chain', '0 → 1 → 2 → 3', () => run(4, [[0, 1], [1, 2], [2, 3]], [[0, 3], [3, 0]]));
""",
        ),
    ],
)
