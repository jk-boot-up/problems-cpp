"""990. Satisfiability of Equality Equations"""

PROBLEM = dict(
    num=990,
    slug='satisfiability-of-equality-equations',
    title='Satisfiability of Equality Equations',
    diff='Medium',
    topic='Union Find',
    spec=r"""
Each equation is `"x==y"` or `"x!=y"` with single letters. Return whether numbers can be assigned to the letters so that all equations hold.

**Example**
```
["a==b","b!=a"] → false
["b==a","a==b"] → true
```

**Constraints**
* `1 <= equations.length <= 500`
""",
    test=r"""
static EquationsPossible solution;

TEST(examples) {
    expectFalse(solution.equationsPossible({"a==b", "b!=a"}));
    expectTrue(solution.equationsPossible({"b==a", "a==b"}));
    expectFalse(solution.equationsPossible({"a!=a"}));
    expectFalse(solution.equationsPossible({"a==b", "b!=c", "c==a"}));
    expectTrue(solution.equationsPossible({"a==b", "c!=d", "b==e"}));
}
""",
    versions=[
        dict(
            name='Color the groups',
            idea='Letters are nodes, equalities are edges; a depth-first search colors each connected group.',
            approach=r"""
**Connected components.** Build the graph from the `==` equations and give each component a number. In every `!=` equation, the numbers must differ.

* Time: **O(n)** — every edge is visited twice.
* Space: **O(n)** — the adjacency lists.
""",
            code=r"""
class EquationsPossible {
public:
    bool equationsPossible(const std::vector<std::string>& equations) {
        std::vector<std::vector<int>> next(26);
        for (const std::string& e : equations) {
            if (e[1] == '!') continue;
            next[e[0] - 'a'].push_back(e[3] - 'a');
            next[e[3] - 'a'].push_back(e[0] - 'a');
        }
        std::vector<int> color(26);
        for (int i = 0; i < 26; ++i) paint(next, color, i, i + 1);
        for (const std::string& e : equations)
            if (e[1] == '!' && color[e[0] - 'a'] == color[e[3] - 'a']) return false;
        return true;
    }

private:
    void paint(const std::vector<std::vector<int>>& next, std::vector<int>& color, int node, int c) {
        if (color[node] != 0) return;
        color[node] = c;
        for (int to : next[node]) paint(next, color, to, c);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(Q) {
  const L = [...new Set(Q.flatMap(e => [e[0], e[3]]))].sort(), n = L.length, N = L.map((x, i) => ({ id: x, label: x, x: 170 + 110 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), y: 125 + 90 * Math.sin(2 * Math.PI * i / n - Math.PI / 2) })), E = Q.filter(e => e[1] === '=').map(e => [e[0], e[3]]), C = {}, K = ['ok', 'alt', 'cur', 'sel', 'bad']; const V = () => A.graph('equalities', N, E, { hl: Object.fromEntries(Object.entries(C).map(([x, c]) => [x, K[c % 5]])) }); A.step('Equalities are edges.', A.arr('equations', Q, { noIdx: true }), V()); let c = 0; for (const s of L) { if (s in C) continue; const g = []; (function f(x) { if (x in C) return; C[x] = c; g.push(x); E.forEach(([a, b]) => { if (a === x) f(b); if (b === x) f(a); }); })(s); A.step(`Group ${c}: ${g.join(', ')}.`, V(), A.map('group', C)); c++; } for (let i = 0; i < Q.length; i++) { const e = Q[i]; if (e[1] === '=') continue; const o = C[e[0]] !== C[e[3]]; A.step(`${e}: groups ${C[e[0]]} and ${C[e[3]]}.`, A.arr('equations', Q, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), V()); if (!o) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('All equations can hold.', A.text('Result', true, 'ok'));
}
A.scenario('Possible', '4 equations', () => run(['a==b', 'c!=d', 'b==e', 'e!=c']));
A.scenario('Contradiction', '4 equations', () => run(['a==b', 'c==d', 'b==c', 'a!=d']));
""",
        ),
        dict(
            name='Join equals, then check',
            idea='All == equations form groups; a != within a group is a contradiction.',
            approach=r"""
**Order matters.** First process all equalities with union-find. Then check the inequalities: both letters must have different roots. Otherwise, give each group its own number.

* Time: **O(n)** — two passes; the chains have at most 26 letters.
* Space: **O(1)** — 26 parents.
""",
            code=r"""
class EquationsPossible {
public:
    bool equationsPossible(const std::vector<std::string>& equations) {
        std::vector<int> parent(26);
        for (int i = 0; i < 26; ++i) parent[i] = i;
        for (const std::string& e : equations)
            if (e[1] == '=') parent[find(parent, e[0] - 'a')] = find(parent, e[3] - 'a');
        for (const std::string& e : equations)
            if (e[1] == '!' && find(parent, e[0] - 'a') == find(parent, e[3] - 'a')) return false;
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) { return parent[x] == x ? x : (parent[x] = find(parent, parent[x])); }
};
""",
            trace=r"""
function run(Q) {
  const P = {}; Q.forEach(e => { P[e[0]] = e[0]; P[e[3]] = e[3]; }); const f = x => (P[x] === x ? x : f(P[x])); const V = (i, c) => [A.arr('equations', Q, { noIdx: true, hl: { [i]: c } }), A.map('parent', P)]; A.step('Every letter is its own group.', V(-1, '')); Q.forEach((e, i) => { if (e[1] !== '=') return; const a = f(e[0]), b = f(e[3]); P[a] = b; A.step(a === b ? `${e}: already in one group.` : `${e}: join the groups of ${a} and ${b}.`, V(i, 'cur')); }); for (let i = 0; i < Q.length; i++) { const e = Q[i]; if (e[1] === '=') continue; const a = f(e[0]), b = f(e[3]), o = a !== b; A.step(`${e}: roots ${a} and ${b}${o ? ' differ' : ', a contradiction'}.`, V(i, o ? 'ok' : 'bad')); if (!o) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } A.step('All equations can hold.', A.text('Result', true, 'ok'));
}
A.scenario('Contradiction over three letters', '3 equations', () => run(['a==b', 'b!=c', 'c==a']));
A.scenario('Possible', '4 equations', () => run(['a==b', 'c!=d', 'b==e', 'e!=c']));
""",
        ),
    ],
)
