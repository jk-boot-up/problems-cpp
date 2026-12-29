"""3203. Find Minimum Diameter After Merging Two Trees"""

PROBLEM = dict(
    num=3203,
    slug='find-minimum-diameter-after-merging-two-trees',
    title='Find Minimum Diameter After Merging Two Trees',
    diff='Hard',
    topic='Tree',
    spec=r"""
Two trees are given by their edges. Connect one node of the first with one node of the second by a new edge. Return the smallest possible diameter (longest path, in edges) of the result.

**Example**
```
edges1 = [[0,1],[0,2],[0,3]], edges2 = [[0,1]] → 3
```

**Constraints**
* up to `10^5` nodes each
""",
    test=r"""
static MergeTreesDiameter solution;

TEST(examples) {
    expectEqual(3, solution.minimumDiameterAfterMerge({{0, 1}, {0, 2}, {0, 3}}, {{0, 1}}));
    expectEqual(5, solution.minimumDiameterAfterMerge({{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}},
                                                      {{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}));
    expectEqual(1, solution.minimumDiameterAfterMerge({}, {}));
    expectEqual(5, solution.minimumDiameterAfterMerge({{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}, {}));
}
""",
    versions=[
        dict(
            name='Search from every node',
            idea='Compute the largest distance from every node; the minimum belongs to the center, the maximum is the diameter.',
            approach=r"""
**Radius and diameter.** The best node to connect is the one whose largest distance is smallest. The result is the maximum of both diameters and `radius1 + 1 + radius2`.

* Time: **O(n² + m²)** — a search from every node.
* Space: **O(n + m)** — adjacency lists and queue.
""",
            code=r"""
class MergeTreesDiameter {
public:
    int minimumDiameterAfterMerge(const std::vector<std::vector<int>>& edges1,
                                  const std::vector<std::vector<int>>& edges2) {
        std::vector<int> a = radiusAndDiameter(edges1);
        std::vector<int> b = radiusAndDiameter(edges2);
        return std::max(std::max(a[1], b[1]), a[0] + 1 + b[0]);
    }

private:
    std::vector<int> radiusAndDiameter(const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(edges) + 1, radius = n, diameter = 0;
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        for (int start = 0; start < n; ++start) {
            int far = 0;
            std::queue<std::vector<int>> queue;  // node, parent, distance
            queue.push({start, -1, 0});
            while (!queue.empty()) {
                std::vector<int> p = std::move(queue.front());
                queue.pop();
                far = p[2];
                for (int to : next[p[0]])
                    if (to != p[1]) queue.push({to, p[0], p[2] + 1});
            }
            radius = std::min(radius, far);
            diameter = std::max(diameter, far);
        }
        return {radius, diameter};
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(T) {
  const L = T.map(t => t.p.map((_, i) => String(i))), E = T.flatMap((t, k) => t.e.map(([a, b]) => [`${k}:${a}`, `${k}:${b}`])), N = () => T.flatMap((t, k) => t.p.map(([x, y], i) => ({ id: `${k}:${i}`, label: L[k][i], x: x + k * 210, y }))), R = [], D = [], C = []; A.step('How far is the farthest node from each node?', A.graph('trees', N(), E)); T.forEach((t, k) => { const F = t.p.map((_, s) => { const v = t.p.map(() => -1), q = [s]; v[s] = 0; for (const u of q) for (const [a, b] of t.e) { const w = a === u ? b : b === u ? a : -1; if (w >= 0 && v[w] < 0) { v[w] = v[u] + 1; q.push(w); } } const m = Math.max(...v); L[k][s] = `→${m}`; A.step(`${k ? 'Second' : 'First'} tree, node ${s}: the farthest node is ${m} away.`, A.graph('largest distances', N(), E, { hl: { [`${k}:${s}`]: 'cur' } })); return m; }); R.push(Math.min(...F)); D.push(Math.max(...F)); C.push(F.indexOf(R[k])); }); const m = R[0] + R[1] + 1, r = Math.max(...D, m); A.step(`Connect the nodes with the smallest values: ${R[0]} + 1 + ${R[1]} = ${m}.`, A.graph('merged', N(), [...E, [`0:${C[0]}`, `1:${C[1]}`]], { hl: { [`0:${C[0]}`]: 'ok', [`1:${C[1]}`]: 'ok' } }), A.vars({ 'diameter 1': D[0], 'diameter 2': D[1] })); A.step(`Smallest possible diameter: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Star and edge', '4 and 2 nodes', () => run([{ e: [[0, 1], [0, 2], [0, 3]], p: [[90, 110], [90, 30], [30, 190], [150, 190]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
""",
        ),
        dict(
            name='Two searches per tree',
            idea='Connect the middle nodes of both trees; only the two diameters matter.',
            approach=r"""
**Centers.** From the center of a tree with diameter `d`, every node is at most `⌈d / 2⌉` away. A path over the new edge therefore has at most `⌈d1 / 2⌉ + 1 + ⌈d2 / 2⌉` edges, and no connection is better. The old diameters remain, so take the maximum of the three. A diameter needs two searches: the farthest node from anywhere is one end of a longest path; the farthest from there is the other.

* Time: **O(n + m)** — two breadth-first searches per tree.
* Space: **O(n + m)** — adjacency lists.
""",
            code=r"""
class MergeTreesDiameter {
public:
    int minimumDiameterAfterMerge(const std::vector<std::vector<int>>& edges1,
                                  const std::vector<std::vector<int>>& edges2) {
        int a = diameter(edges1), b = diameter(edges2);
        return std::max(std::max(a, b), (a + 1) / 2 + (b + 1) / 2 + 1);
    }

private:
    int diameter(const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(edges.size() + 1);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> end = farthest(next, 0);
        return farthest(next, end[0])[1];
    }

    std::vector<int> farthest(const std::vector<std::vector<int>>& next, int start) {
        std::vector<int> distance(next.size(), -1);
        distance[start] = 0;
        std::queue<int> queue;
        queue.push(start);
        int node = start;
        while (!queue.empty()) {
            node = queue.front();
            queue.pop();
            for (int to : next[node]) {
                if (distance[to] >= 0) continue;
                distance[to] = distance[node] + 1;
                queue.push(to);
            }
        }
        return {node, distance[node]};
    }
};
""",
            trace=r"""
function run(T) {
  const D = []; const N = d => T.flatMap((t, k) => t.p.map(([x, y], i) => ({ id: `${k}:${i}`, label: d && d.k === k ? d.v[i] : i, x: x + k * 210, y }))), E = T.flatMap((t, k) => t.e.map(([a, b]) => [`${k}:${a}`, `${k}:${b}`])); const S = (k, s) => { const v = T[k].p.map(() => -1), q = [s]; v[s] = 0; for (const u of q) for (const [a, b] of T[k].e) { const w = a === u ? b : b === u ? a : -1; if (w >= 0 && v[w] < 0) { v[w] = v[u] + 1; q.push(w); } } return { v, f: q.at(-1), k }; }; A.step('Two trees.', A.graph('trees', N(), E)); T.forEach((t, k) => { const a = S(k, 0), b = S(k, a.f); A.step(`${k ? 'Second' : 'First'} tree: distances from node 0. Node ${a.f} is farthest.`, A.graph('distances', N(a), E, { hl: { [`${k}:0`]: 'cur', [`${k}:${a.f}`]: 'ok' } })); D.push(b.v[b.f]); A.step(`Distances from node ${a.f}: the diameter is ${D[k]}.`, A.graph('distances', N(b), E, { hl: { [`${k}:${a.f}`]: 'cur', [`${k}:${b.f}`]: 'ok' } }), A.vars(Object.fromEntries(D.map((d, i) => [`diameter ${i + 1}`, d])))); const r = Math.ceil(D[k] / 2), c = t.p.findIndex((_, i) => Math.max(...S(k, i).v) === r); t.c = c; }); const [a, b] = D, m = Math.ceil(a / 2) + Math.ceil(b / 2) + 1, r = Math.max(a, b, m); A.step(`Connect the centers: ⌈${a}/2⌉ + 1 + ⌈${b}/2⌉ = ${m}.`, A.graph('merged', N(), [...E, [`0:${T[0].c}`, `1:${T[1].c}`]], { hl: { [`0:${T[0].c}`]: 'ok', [`1:${T[1].c}`]: 'ok' } })); A.step(`Maximum of ${a}, ${b} and ${m}: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Star and edge', '4 and 2 nodes', () => run([{ e: [[0, 1], [0, 2], [0, 3]], p: [[90, 110], [90, 30], [30, 190], [150, 190]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
A.scenario('A long path decides', '6 and 2 nodes', () => run([{ e: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], p: [[30, 40], [90, 40], [150, 40], [150, 120], [90, 120], [30, 120]] }, { e: [[0, 1]], p: [[60, 60], [60, 170]] }]));
""",
        ),
    ],
)
