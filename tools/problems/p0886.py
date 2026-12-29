"""886. Possible Bipartition"""

PROBLEM = dict(
    num=886,
    slug='possible-bipartition',
    title='Possible Bipartition',
    diff='Medium',
    topic='Union Find',
    spec=r"""
Split people 1 to `n` into two groups so that no pair in `dislikes` is in the same group. Return whether this is possible.

**Example**
```
n = 4, dislikes = [[1,2],[1,3],[2,4]] → true
n = 3, dislikes = [[1,2],[1,3],[2,3]] → false
```

**Constraints**
* `1 <= n <= 2000`, up to `10^4` pairs
""",
    test=r"""
static PossibleBipartition solution;

TEST(examples) {
    expectTrue(solution.possibleBipartition(4, {{1, 2}, {1, 3}, {2, 4}}));
    expectFalse(solution.possibleBipartition(3, {{1, 2}, {1, 3}, {2, 3}}));
    expectFalse(solution.possibleBipartition(5, {{1, 2}, {2, 3}, {3, 4}, {4, 5}, {1, 5}}));
    expectTrue(solution.possibleBipartition(1, {}));
    expectTrue(solution.possibleBipartition(6, {{1, 2}, {3, 4}, {5, 6}, {1, 4}, {3, 6}}));
}
""",
    versions=[
        dict(
            name='Colour the graph with BFS',
            idea='Give neighbours opposite colours; a conflict means it is impossible.',
            approach=r"""
**Two colours.** Start each uncoloured person with colour 1 and give all disliked people the opposite colour, layer by layer. If two connected people get the same colour, there is an odd cycle and no split.

* Time: **O(n + e)** — every person and pair once.
* Space: **O(n + e)** — adjacency lists and queue.
""",
            code=r"""
class PossibleBipartition {
public:
    bool possibleBipartition(int n, const std::vector<std::vector<int>>& dislikes) {
        std::vector<std::vector<int>> adj(n + 1);
        for (const std::vector<int>& d : dislikes) {
            adj[d[0]].push_back(d[1]);
            adj[d[1]].push_back(d[0]);
        }
        std::vector<int> color(n + 1);
        std::queue<int> queue;
        for (int i = 1; i <= n; ++i) {
            if (color[i] != 0) continue;
            color[i] = 1;
            queue.push(i);
            while (!queue.empty()) {
                int x = queue.front();
                queue.pop();
                for (int y : adj[x]) {
                    if (color[y] == color[x]) return false;
                    if (color[y] == 0) {
                        color[y] = -color[x];
                        queue.push(y);
                    }
                }
            }
        }
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, D) {
  const N = [...Array(n).keys()].map(i => ({ id: i + 1 })), c = {}, V = x => A.graph('dislikes', N, D, { hl: { ...Object.fromEntries(Object.entries(c).map(([k, v]) => [k, v > 0 ? 'sel' : 'alt'])), ...x } }); A.step('Give people who dislike each other different colours.', V({}));
  for (let i = 1; i <= n; i++) { if (c[i]) continue; c[i] = 1; const q = [i]; A.step(`Person ${i} starts group A.`, V({})); while (q.length) { const x = q.shift(), nw = []; for (const [a, b] of D) { const y = a === x ? b : b === x ? a : 0; if (!y) continue; if (c[y] === c[x]) { A.step(`${x} and ${y} would be in the same group: conflict.`, V({ [x]: 'bad', [y]: 'bad' })); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } if (!c[y]) { c[y] = -c[x]; q.push(y); nw.push(y); } } if (nw.length) A.step(`${nw.join(', ')} must be in the other group than ${x}.`, V({ [x]: 'cur' })); } }
  A.step('Everyone has a group without conflict.', V({}), A.text('Result', 'true', 'ok'));
}
A.scenario('Two groups work', '4 people', () => run(4, [[1, 2], [1, 3], [2, 4]]));
A.scenario('A triangle of dislikes', '3 people', () => run(3, [[1, 2], [1, 3], [2, 3]]));
""",
        ),
        dict(
            name='Union the enemies of a person',
            idea='Everyone a person dislikes must be together in the other group.',
            approach=r"""
**Enemies of my enemy.** For each pair `(a, b)`: if both are already in the same set, it is impossible. Otherwise `b` belongs with the other people disliked by `a`, and `a` with those disliked by `b`. Remembering one enemy per person is enough, because all
enemies are in one set.

* Time: **O(n + e · α(n))** — nearly linear in the number of pairs `e`.
* Space: **O(n)** — parents and one enemy each.
""",
            code=r"""
class PossibleBipartition {
public:
    bool possibleBipartition(int n, const std::vector<std::vector<int>>& dislikes) {
        std::vector<int> parent(n + 1);
        std::vector<int> enemy(n + 1);
        for (int i = 0; i <= n; ++i) parent[i] = i;
        for (const std::vector<int>& d : dislikes) {
            int a = d[0], b = d[1];
            if (find(parent, a) == find(parent, b)) return false;
            if (enemy[a] == 0) enemy[a] = b;
            else parent[find(parent, b)] = find(parent, enemy[a]);
            if (enemy[b] == 0) enemy[b] = a;
            else parent[find(parent, a)] = find(parent, enemy[b]);
        }
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(n, D) {
  const p = [...Array(n + 1).keys()], en = {}, f = x => { while (p[x] !== x) x = p[x]; return x; }, N = [...Array(n).keys()].map(i => ({ id: i + 1 })); const sets = () => { const g = {}; for (let i = 1; i <= n; i++) (g[f(i)] ||= []).push(i); return A.map('must be together', Object.fromEntries(Object.values(g).map((s, i) => [`set ${i + 1}`, s]))); };
  A.step('Lines connect people who dislike each other.', A.graph('dislikes', N, D), sets());
  for (const [a, b] of D) { if (f(a) === f(b)) { A.step(`${a} and ${b} must be together, but they dislike each other.`, A.graph('dislikes', N, D, { hl: { [a]: 'bad', [b]: 'bad' } }), sets()); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } const s = []; if (en[a]) { p[f(b)] = f(en[a]); s.push(`${b} joins ${en[a]}, both disliked by ${a}`); } else en[a] = b; if (en[b]) { p[f(a)] = f(en[b]); s.push(`${a} joins ${en[b]}, both disliked by ${b}`); } else en[b] = a; A.step(`${a} dislikes ${b}: ${s.join('; ') || 'remember them as enemies'}.`, A.graph('dislikes', N, D, { hl: { [a]: 'cur', [b]: 'alt' } }), sets()); }
  A.step('No conflict: two groups are possible.', A.text('Result', 'true', 'ok'));
}
A.scenario('Two groups work', '4 people', () => run(4, [[1, 2], [1, 3], [2, 4]]));
A.scenario('A triangle of dislikes', '3 people', () => run(3, [[1, 2], [1, 3], [2, 3]]));
""",
        ),
    ],
)
