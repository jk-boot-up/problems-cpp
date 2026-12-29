"""399. Evaluate Division"""

PROBLEM = dict(
    num=399,
    slug='evaluate-division',
    title='Evaluate Division',
    diff='Medium',
    topic='Graph General',
    spec=r"""
You are given equations `Ai / Bi = values[i]` between variables (strings). For each query `Cj / Dj`, return its value, or `-1.0` if it
cannot be determined. Variables that never appear in an equation are unknown (even `x / x` gives `-1.0`). There are no contradictions
or divisions by zero.

**Example**
```
Input:  equations = [["a","b"],["b","c"]], values = [2.0,3.0]
        queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
Output: [6.0, 0.5, -1.0, 1.0, -1.0]
```

**Constraints**
* `1 <= equations.length, queries.length <= 20`; `0 < values[i] <= 20`
""",
    test=r"""
TEST(example) {
    EvaluateDivision solution;
    std::vector<double> out = solution.calcEquation({{"a", "b"}, {"b", "c"}}, {2.0, 3.0},
                                                    {{"a", "c"}, {"b", "a"}, {"a", "e"}, {"a", "a"}, {"x", "x"}});
    expectNear({6.0, 0.5, -1.0, 1.0, -1.0}, out, 1e-9);
}

TEST(disconnectedComponents) {
    EvaluateDivision solution;
    std::vector<double> out = solution.calcEquation({{"a", "b"}, {"c", "d"}}, {1.5, 2.5}, {{"a", "d"}, {"d", "c"}});
    expectNear({-1.0, 0.4}, out, 1e-9);
}
""",
    versions=[
        dict(
            name='Weighted union-find',
            idea="Keep each variable's ratio to its group root; two variables in the same group divide via their ratios.",
            approach=r"""
**Union-find with weights.** `parent[x]` and `weight[x] = x / parent[x]`. `find` compresses paths and multiplies weights so each
variable stores its ratio to the root. For `a / b = k`, join the roots so the ratios stay consistent. A query `c / d` is
`weight[c] / weight[d]` when both share a root. Both maps are `MyHashMap`s.

* Time: **O((E + Q)·α(V))** — almost constant per operation thanks to path compression.
* Space: **O(V)** — the parent and weight maps.
""",
            code=r"""
class EvaluateDivision {
    MyHashMap<std::string, std::string> parent;
    MyHashMap<std::string, double> weight;  // x / parent(x)

    std::string find(const std::string& x) {
        std::string p = parent.at(x);
        if (p != x) {
            std::string root = find(p);
            weight[x] = weight.at(x) * weight.at(p);
            parent[x] = std::move(root);
        }
        return parent.at(x);
    }

public:
    std::vector<double> calcEquation(const std::vector<std::vector<std::string>>& equations,
                                     const std::vector<double>& values,
                                     const std::vector<std::vector<std::string>>& queries) {
        for (int i = 0; i < std::ssize(values); ++i) {
            const std::string& a = equations[i][0];
            const std::string& b = equations[i][1];
            for (const std::string& v : std::vector<std::string>{a, b}) {
                if (!parent.contains(v)) {
                    parent[v] = v;
                    weight[v] = 1.0;
                }
            }
            std::string ra = find(a);
            std::string rb = find(b);
            if (ra != rb) {
                parent[ra] = rb;
                weight[ra] = values[i] * weight.at(b) / weight.at(a);
            }
        }
        std::vector<double> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            const std::string& c = queries[i][0];
            const std::string& d = queries[i][1];
            if (!parent.contains(c) || !parent.contains(d) || find(c) != find(d)) out[i] = -1.0;
            else out[i] = weight.at(c) / weight.at(d);
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(eqs, vals, queries) {
  const par = new Map(), w = new Map();
  const find = x => { const p = par.get(x); if (p !== x) { const r = find(p); w.set(x, w.get(x) * w.get(p)); par.set(x, r); } return par.get(x); };
  const show = () => A.hashTable('parent (ratio to parent)', new Map([...par].map(([k, v]) => [k, `${v} ×${+w.get(k).toFixed(3)}`])));
  eqs.forEach(([a, b], i) => {
    [a, b].forEach(v => { if (!par.has(v)) { par.set(v, v); w.set(v, 1); } });
    const ra = find(a), rb = find(b);
    if (ra !== rb) { par.set(ra, rb); w.set(ra, vals[i] * w.get(b) / w.get(a)); }
    A.step(`${a} / ${b} = ${vals[i]}: join ${ra}'s group under ${rb}, with a ratio that keeps both equations true.`, show());
  });
  const out = queries.map(([c, d]) => (!par.has(c) || !par.has(d) || find(c) !== find(d) ? -1 : +(w.get(c) / w.get(d)).toFixed(4)));
  A.step('Each query divides the two variables’ ratios to their shared root.', show(), A.arr('answers', out));
}
A.scenario('Chain a → b → c', 'a/b = 2, b/c = 3', () => run([['a', 'b'], ['b', 'c']], [2, 3], [['a', 'c'], ['b', 'a'], ['a', 'e']]));
""",
        ),
        dict(
            name='Weighted graph + DFS',
            idea='Each equation a / b = k is an edge a → b with weight k (and b → a with 1/k); a query is a path product.',
            approach=r"""
**Graph search.** Build a `MyHashMap` of `MyHashMap`s with an edge `a → b` of weight `k` and `b → a` of weight
`1/k`. For each query, DFS from `C` to `D` multiplying weights along the path, with a `MyHashSet` of visited variables.

* Time: **O(Q·(V + E))** — one graph search per query.
* Space: **O(V + E)** — the adjacency maps.
""",
            code=r"""
class EvaluateDivision {
    using Graph = MyHashMap<std::string, MyHashMap<std::string, double>>;

public:
    std::vector<double> calcEquation(const std::vector<std::vector<std::string>>& equations,
                                     const std::vector<double>& values,
                                     const std::vector<std::vector<std::string>>& queries) {
        Graph graph;
        for (int i = 0; i < std::ssize(values); ++i) {
            const std::string &a = equations[i][0], &b = equations[i][1];
            graph[a][b] = values[i];
            graph[b][a] = 1.0 / values[i];
        }
        std::vector<double> out;
        for (const std::vector<std::string>& q : queries) {
            MyHashSet<std::string> seen;
            bool known = graph.contains(q[0]) && graph.contains(q[1]);
            out.push_back(known ? dfs(graph, q[0], q[1], seen) : -1.0);
        }
        return out;
    }

private:
    double dfs(const Graph& graph, const std::string& cur, const std::string& target, MyHashSet<std::string>& seen) {
        if (cur == target) return 1.0;
        seen.insert(cur);
        for (const auto& e : graph.at(cur)) {
            if (seen.contains(e.key)) continue;
            double rest = dfs(graph, e.key, target, seen);
            if (rest >= 0) return e.value * rest;
        }
        return -1.0;
    }
};
""",
            trace=r"""
function run(eqs, vals, queries) {
  const vars = [...new Set(eqs.flat())], nodes = vars.map(v => ({ id: v, label: v }));
  const edges = eqs.map(([a, b], i) => [a, b, `×${vals[i]}`]);
  const g = new Map(); eqs.forEach(([a, b], i) => { (g.get(a) || g.set(a, new Map()).get(a)).set(b, vals[i]); (g.get(b) || g.set(b, new Map()).get(b)).set(a, 1 / vals[i]); });
  A.step('Each equation a / b = k becomes an edge a → b with weight k, and b → a with weight 1/k.', A.graph('variables', nodes, edges, { directed: true }));
  const out = [];
  for (const [c, d] of queries) {
    if (!g.has(c) || !g.has(d)) { out.push(-1); A.step(`${c} / ${d}: ${!g.has(c) ? c : d} never appears in an equation, so the answer is -1.`, A.graph('variables', nodes, edges, { directed: true }), A.arr('answers', out)); continue; }
    const seen = new Set(), path = [];
    const dfs = (cur, prod) => { if (cur === d) return prod; seen.add(cur); for (const [nx, w] of g.get(cur)) if (!seen.has(nx)) { path.push([cur, nx, w]); const r = dfs(nx, prod * w); if (r >= 0) return r; path.pop(); } return -1; };
    const r = dfs(c, 1); out.push(+r.toFixed(4));
    const hl = { [c]: 'cur', [d]: 'ok' }; path.forEach(([a, b]) => { hl[a] = hl[a] || 'sel'; hl[b] = hl[b] || 'sel'; });
    A.step(r < 0 ? `${c} / ${d}: no path connects them, so the answer is -1.` : `${c} / ${d}: follow the path ${[c, ...path.map(p => p[1])].join(' → ')} and multiply the weights: ${path.map(p => +p[2].toFixed(4)).join(' × ') || '1'} = ${+r.toFixed(4)}.`, A.graph('variables', nodes, edges.map(e => { const on = path.some(([a, b]) => (a === e[0] && b === e[1]) || (a === e[1] && b === e[0])); return [...e.slice(0, 3), on ? 'ok' : '']; }), { directed: true, hl }), A.arr('answers', out, { hl: { [out.length - 1]: r < 0 ? 'bad' : 'ok' } }));
  }
}
A.scenario('Chain a → b → c', 'a/b = 2, b/c = 3', () => run([['a', 'b'], ['b', 'c']], [2, 3], [['a', 'c'], ['b', 'a'], ['a', 'e'], ['a', 'a']]));
""",
        ),
    ],
)
