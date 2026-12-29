"""3532. Path Existence Queries in a Graph I"""

PROBLEM = dict(
    num=3532,
    slug='path-existence-queries-in-a-graph-i',
    title='Path Existence Queries in a Graph I',
    diff='Medium',
    topic='Union Find',
    spec=r"""
Nodes `i` and `j` are connected if `|nums[i] - nums[j]| <= maxDiff`; `nums` is sorted. For each query `[u, v]`, return whether a path exists between `u` and `v`.

**Example**
```
nums = [1,3], maxDiff = 1, [[0,0],[0,1]]                     → [true,false]
nums = [2,5,6,8], maxDiff = 2, [[0,1],[0,2],[1,3],[2,3]]     → [false,false,true,true]
```

**Constraints**
* up to `10^5` nodes and queries
""",
    test=r"""
static PathExistence solution;

TEST(examples) {
    expectEqual({true, false}, solution.pathExistenceQueries(2, {1, 3}, 1, {{0, 0}, {0, 1}}));
    expectEqual({false, false, true, true},
                solution.pathExistenceQueries(4, {2, 5, 6, 8}, 2, {{0, 1}, {0, 2}, {1, 3}, {2, 3}}));
    expectEqual({true}, solution.pathExistenceQueries(3, {4, 4, 4}, 0, {{2, 0}}));
}
""",
    versions=[
        dict(
            name='Union-Find',
            idea='Unite neighbours with a small gap and compare the roots.',
            approach=r"""
**Disjoint sets.** This also works if the edges come in another way. Uniting neighbours is enough: a direct edge between distant nodes means that all gaps in between are small as well.

* Time: **O((n + q) · α(n))** — practically constant per operation.
* Space: **O(n)** — the parents.
""",
            code=r"""
class PathExistence {
public:
    std::vector<bool> pathExistenceQueries(int n, const std::vector<int>& nums, int maxDiff,
                                           const std::vector<std::vector<int>>& queries) {
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (int i = 1; i < n; ++i)
            if (nums[i] - nums[i - 1] <= maxDiff) parent[find(parent, i)] = find(parent, i - 1);
        std::vector<bool> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = find(parent, queries[i][0]) == find(parent, queries[i][1]);
        return out;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, d, Q) {
  const p = a.map((_, i) => i), R = [], F = x => { while (p[x] !== x) x = p[x]; return x; }, X = a.map((_, i) => ({ id: i, label: a[i], x: 40 + 85 * i, y: 45 })), E = []; const V = h => A.graph('nodes', X, E, { hl: h }); A.step('Every node is alone.', V({}), A.arr('parent', p)); for (let i = 1; i < a.length; i++) { const o = a[i] - a[i - 1] <= d; if (o) { p[F(i)] = F(i - 1); E.push([i - 1, i]); } A.step(`${a[i - 1]} and ${a[i]}: gap ${a[i] - a[i - 1]}, ${o ? 'unite' : 'no edge'}.`, V({ [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' }), A.arr('parent', p, { hl: { [i]: 'cur' } })); } for (const [u, v] of Q) { const o = F(u) === F(v); R.push(o); A.step(`Query ${u}, ${v}: roots ${F(u)} and ${F(v)}.`, V({ [u]: o ? 'ok' : 'bad', [v]: o ? 'ok' : 'bad' }), A.arr('answers', R)); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Two groups', 'maxDiff = 2', () => run([2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]));
""",
        ),
        dict(
            name='Number the groups',
            idea='In the sorted array, two neighbours with a large gap separate everything on both sides.',
            approach=r"""
**Groups are ranges.** If the gap between two neighbours is larger than `maxDiff`, no edge can jump over it. Otherwise, both are in the same group. So one pass numbers the groups, and a query compares two numbers.

* Time: **O(n + q)** — one pass, then one comparison per query.
* Space: **O(n)** — the group numbers.
""",
            code=r"""
class PathExistence {
public:
    std::vector<bool> pathExistenceQueries(int n, const std::vector<int>& nums, int maxDiff,
                                           const std::vector<std::vector<int>>& queries) {
        std::vector<int> group(n);
        for (int i = 1; i < n; ++i) group[i] = group[i - 1] + (nums[i] - nums[i - 1] > maxDiff ? 1 : 0);
        std::vector<bool> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = group[queries[i][0]] == group[queries[i][1]];
        return out;
    }
};
""",
            trace=r"""
function run(a, d, Q) {
  const g = a.map(() => ''), R = []; g[0] = 0; A.step(`Gaps up to ${d} connect neighbours.`, A.arr('nums', a), A.arr('group', g)); for (let i = 1; i < a.length; i++) { const o = a[i] - a[i - 1] <= d; g[i] = g[i - 1] + (o ? 0 : 1); A.step(`${a[i - 1]} to ${a[i]}: gap ${a[i] - a[i - 1]}, ${o ? 'same group' : 'a new group begins'}.`, A.arr('nums', a, { hl: { [i - 1]: o ? 'ok' : 'bad', [i]: o ? 'ok' : 'bad' } }), A.arr('group', g, { hl: { [i]: 'cur' } })); } for (const [u, v] of Q) { const o = g[u] === g[v]; R.push(o); A.step(`Query ${u}, ${v}: groups ${g[u]} and ${g[v]}.`, A.arr('group', g, { hl: { [u]: o ? 'ok' : 'bad', [v]: o ? 'ok' : 'bad' } }), A.arr('answers', R)); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Two groups', 'maxDiff = 2', () => run([2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]));
A.scenario('Three groups', 'maxDiff = 1', () => run([1, 2, 4, 5, 6, 9], 1, [[0, 1], [2, 4], [1, 2], [4, 5]]));
""",
        ),
    ],
)
