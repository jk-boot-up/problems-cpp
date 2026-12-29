"""947. Most Stones Removed with Same Row or Column"""

PROBLEM = dict(
    num=947,
    slug='most-stones-removed-with-same-row-or-column',
    title='Most Stones Removed with Same Row or Column',
    diff='Medium',
    topic='Union Find',
    spec=r"""
A stone can be removed if another remaining stone is in the same row or column. Return the largest number of stones that can be removed.

**Example**
```
[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]] → 5
[[0,0],[0,2],[1,1],[2,0],[2,2]]       → 3
[[0,0]]                               → 0
```

**Constraints**
* `1 <= stones.length <= 1000`, coordinates up to `10^4`
""",
    test=r"""
static MostStonesRemoved solution;

TEST(examples) {
    expectEqual(5, solution.removeStones({{0, 0}, {0, 1}, {1, 0}, {1, 2}, {2, 1}, {2, 2}}));
    expectEqual(3, solution.removeStones({{0, 0}, {0, 2}, {1, 1}, {2, 0}, {2, 2}}));
    expectEqual(0, solution.removeStones({{0, 0}}));
    expectEqual(1, solution.removeStones({{5000, 1}, {5000, 9999}}));
}
""",
    versions=[
        dict(
            name='DFS over stones',
            idea='Search from every unvisited stone to all stones in its row or column.',
            approach=r"""
**Connected stones.** Two stones are neighbours if they share a row or a column. Count the groups with a depth-first search that compares each stone with all others.

* Time: **O(n²)** — every pair of stones.
* Space: **O(n)** — visited marks and recursion.
""",
            code=r"""
class MostStonesRemoved {
public:
    int removeStones(const std::vector<std::vector<int>>& stones) {
        std::vector<bool> seen(stones.size());
        int groups = 0;
        for (int i = 0; i < std::ssize(stones); ++i) {
            if (seen[i]) continue;
            ++groups;
            visit(stones, i, seen);
        }
        return std::ssize(stones) - groups;
    }

private:
    void visit(const std::vector<std::vector<int>>& stones, int i, std::vector<bool>& seen) {
        seen[i] = true;
        for (int j = 0; j < std::ssize(stones); ++j)
            if (!seen[j] && (stones[i][0] == stones[j][0] || stones[i][1] == stones[j][1])) visit(stones, j, seen);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(S) {
  const G = Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => S.some(s => s[0] === r && s[1] === c) ? '●' : '')), hl = {}, seen = new Set(); let g = 0; A.step('Stones in the same row or column belong together.', A.grid('stones', G));
  const f = i => { seen.add(i); hl[S[i]] = g % 2 ? 'cur' : 'alt'; A.step(`Visit (${S[i].join(', ')}) in group ${g}.`, A.grid('stones', G, { hl }), A.vars({ groups: g })); S.forEach((s, j) => { if (!seen.has(j) && (s[0] === S[i][0] || s[1] === S[i][1])) f(j); }); }; S.forEach((_, i) => { if (!seen.has(i)) { g++; f(i); } });
  A.step(`${S.length} − ${g} = ${S.length - g} stones can be removed.`, A.text('Result', S.length - g, 'ok'));
}
A.scenario('A lonely stone', '5 stones', () => run([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]));
""",
        ),
        dict(
            name='Union rows and columns',
            idea='All stones of a connected group but one can be removed, so count the groups.',
            approach=r"""
**A stone joins its row with its column.** Treat every row and every column as a node, and each stone as a link between the two. In each connected group, stones can be removed from the outside in until one is left. The answer is stones minus groups.

* Time: **O(n · α(n))** — one union per stone.
* Space: **O(n)** — rows and columns that occur.
""",
            code=r"""
class MostStonesRemoved {
    MyHashMap<int, int> parent;
    int groups = 0;

public:
    int removeStones(const std::vector<std::vector<int>>& stones) {
        parent.clear();
        groups = 0;
        for (const std::vector<int>& s : stones) {
            int a = find(s[0]), b = find(~s[1]);  // ~column never equals a row
            if (a == b) continue;
            parent[a] = b;
            --groups;
        }
        return static_cast<int>(stones.size()) - groups;
    }

private:
    int find(int x) {
        if (parent.putIfAbsent(x, x)) ++groups;
        while (parent.at(x) != x) {
            parent[x] = parent.at(parent.at(x));
            x = parent.at(x);
        }
        return x;
    }
};
""",
            trace=r"""
function run(S) {
  const p = {}, f = x => { p[x] ??= x; while (p[x] !== x) x = p[x]; return x; }, R = Math.max(...S.map(s => s[0])) + 1, C = Math.max(...S.map(s => s[1])) + 1, G = Array.from({ length: R }, (_, r) => Array.from({ length: C }, (_, c) => S.some(s => s[0] === r && s[1] === c) ? '●' : '')); const V = (hl) => { const g = {}; Object.keys(p).forEach(k => (g[f(k)] ||= []).push(k)); return [A.grid('stones', G, { hl }), A.map('linked rows and columns', Object.fromEntries(Object.values(g).map((x, i) => [`group ${i + 1}`, x])))]; };
  A.step('Each stone links its row (r) with its column (c).', A.grid('stones', G)); for (const [r, c] of S) { const a = f(`r${r}`), b = f(`c${c}`); if (a !== b) p[a] = b; A.step(a !== b ? `Stone (${r}, ${c}) links row ${r} and column ${c}.` : `Row ${r} and column ${c} are linked already.`, V({ [`${r},${c}`]: a !== b ? 'ok' : 'alt' })); }
  const n = new Set(Object.keys(p).map(f)).size; A.step(`${S.length} stones in ${n} group${n > 1 ? 's' : ''}: one stone stays in each, so ${S.length - n} can go.`, V({}), A.text('Result', S.length - n, 'ok'));
}
A.scenario('One group', '6 stones', () => run([[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]));
A.scenario('A lonely stone', '5 stones', () => run([[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]));
""",
        ),
    ],
)
