"""3161. Block Placement Queries"""

PROBLEM = dict(
    num=3161,
    slug='block-placement-queries',
    title='Block Placement Queries',
    diff='Hard',
    topic='Segment Tree',
    spec=r"""
On a number line starting at 0, handle two kinds of query: `[1, x]` builds an obstacle at `x`; `[2, x, sz]` asks whether a block of size `sz` can be placed somewhere within
`[0, x]` without crossing an obstacle (touching is fine). Return the answers to the second kind.

**Example**
```
[[1,2],[2,3,3],[2,3,1],[2,2,2]]         → [false,true,true]
[[1,7],[2,7,6],[1,2],[2,7,5],[2,7,6]]   → [true,true,false]
```

**Constraints**
* `1 <= queries.length <= 1.5 * 10^5`, `x, sz <= 5 * 10^4`
""",
    test=r"""
static BlockPlacementQueries solution;

TEST(examples) {
    expectEqual({false, true, true}, solution.getResults({{1, 2}, {2, 3, 3}, {2, 3, 1}, {2, 2, 2}}));
    expectEqual({true, true, false}, solution.getResults({{1, 7}, {2, 7, 6}, {1, 2}, {2, 7, 5}, {2, 7, 6}}));
    expectEqual({true, false}, solution.getResults({{2, 4, 4}, {2, 4, 5}}));
}
""",
    versions=[
        dict(
            name='Walk over the obstacles',
            idea='Keep obstacles sorted and, for each question, walk from 0 to x looking for a big enough gap.',
            approach=r"""
**Direct scan.** A `std::set` keeps the obstacles in order. For a question, visit those up to `x`, compare consecutive distances with `sz`, and check the last stretch.

* Time: **O(q²)** — a question may pass every obstacle.
* Space: **O(q)** — the obstacles.
""",
            code=r"""
class BlockPlacementQueries {
public:
    std::vector<bool> getResults(const std::vector<std::vector<int>>& queries) {
        std::set<int> obstacles;
        std::vector<bool> answers;
        for (const std::vector<int>& q : queries) {
            if (q[0] == 1) {
                obstacles.insert(q[1]);
                continue;
            }
            int last = 0;
            bool fits = false;
            for (int o : obstacles) {
                if (o > q[1]) break;
                fits = fits || o - last >= q[2];
                last = o;
            }
            answers.push_back(fits || q[1] - last >= q[2]);
        }
        return answers;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(qs) {
  const ob = [], out = []; A.step('Keep the obstacles sorted.', A.arr('obstacles', ob, { noIdx: true }));
  for (const [t, x, sz] of qs) { if (t === 1) { ob.push(x); ob.sort((a, b) => a - b); A.step(`Build at ${x}.`, A.arr('obstacles', ob, { noIdx: true, hl: { [ob.indexOf(x)]: 'cur' } })); } else { const pts = [0, ...ob.filter(o => o <= x), x], g = pts.slice(1).map((p, i) => p - pts[i]), ok = g.some(v => v >= sz); out.push(ok); A.step(`Within 0..${x} the gaps are ${g.join(', ')}. Size ${sz} ${ok ? 'fits' : 'does not fit'}.`, A.arr('obstacles', ob, { noIdx: true }), A.arr('gaps', g, { noIdx: true, hl: Object.fromEntries(g.map((v, i) => [i, v >= sz ? 'ok' : 'bad'])) })); } }
  A.step('All queries answered.', A.arr('Result', out, { noIdx: true }));
}
A.scenario('A gap is split', '5 queries', () => run([[1, 7], [2, 7, 6], [1, 2], [2, 7, 5], [2, 7, 6]]));
""",
        ),
        dict(
            name='Sorted obstacles with a tree of gaps',
            idea='Store at each obstacle the free space just before it; a block fits if the largest gap up to x, or the last partial gap, is big enough.',
            approach=r"""
**Gaps in a segment tree.** A sorted set holds the obstacles. At each obstacle `p`, the tree stores its distance to the previous one. Building at `x` splits one gap: position
`x` gets `x - prev`, and the next obstacle gets `next - x`. For a question, the space is either a full gap ending at an obstacle `<= x` (a
prefix maximum) or the rest between the last obstacle and `x`.

* Time: **O(q log M)** — `M` is the largest coordinate.
* Space: **O(M)** — the tree.
""",
            code=r"""
class BlockPlacementQueries {
    int size = 1;
    std::vector<int> tree;  // maximum tree: at every obstacle, the free gap in front of it

public:
    std::vector<bool> getResults(const std::vector<std::vector<int>>& queries) {
        int max = 0;
        for (const std::vector<int>& q : queries) max = std::max(max, q[1]);
        size = 1;
        while (size <= max) size *= 2;
        tree.assign(2 * size, 0);
        std::set<int> obstacles = {0};
        std::vector<bool> answers;
        for (const std::vector<int>& q : queries) {
            int x = q[1];
            if (q[0] == 1) {
                auto next = obstacles.upper_bound(x);
                set(x, x - *std::prev(next));
                if (next != obstacles.end()) set(*next, *next - x);
                obstacles.insert(x);
            } else {
                int last = *std::prev(obstacles.upper_bound(x));  // the last obstacle at or before x
                answers.push_back(std::max(x - last, maxUpTo(last)) >= q[2]);
            }
        }
        return answers;
    }

private:
    void set(int i, int gap) {
        i += size;
        tree[i] = gap;
        for (; i > 1; i /= 2) tree[i / 2] = std::max(tree[i], tree[i ^ 1]);
    }

    int maxUpTo(int r) {
        int best = 0;
        for (int l = size, h = r + size + 1; l < h; l /= 2, h /= 2) {
            if (l % 2 == 1) best = std::max(best, tree[l++]);
            if (h % 2 == 1) best = std::max(best, tree[--h]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(qs) {
  const M = Math.max(...qs.map(q => q[1])), ob = [0], gap = new Array(M + 1).fill(0), out = []; const V = hl => A.arr('gap before obstacle at', gap, { hl: { ...Object.fromEntries(ob.map(o => [o, 'alt'])), ...hl } });
  A.step('Obstacle positions are purple. Each stores the free space before it.', V({}));
  for (const [t, x, sz] of qs) {
    if (t === 1) { const p = Math.max(...ob.filter(o => o < x)), n = Math.min(...ob.filter(o => o > x)); gap[x] = x - p; ob.push(x); if (n < Infinity) gap[n] = n - x; A.step(`Build at ${x}: the gap before it is ${x - p}${n < Infinity ? `, and the gap before ${n} shrinks to ${n - x}` : ''}.`, V({ [x]: 'cur' })); }
    else { const p = Math.max(...ob.filter(o => o <= x)), full = Math.max(...gap.slice(0, p + 1)), ok = Math.max(full, x - p) >= sz; out.push(ok); A.step(`Size ${sz} within 0..${x}? Largest full gap ${full}, space after the last obstacle ${x - p}: ${ok ? 'yes' : 'no'}.`, V({ [p]: 'sel' }), A.arr('answers', out, { noIdx: true })); }
  }
  A.step('All queries answered.', A.arr('Result', out, { noIdx: true }));
}
A.scenario('One obstacle', '4 queries', () => run([[1, 2], [2, 3, 3], [2, 3, 1], [2, 2, 2]]));
A.scenario('A gap is split', '5 queries', () => run([[1, 7], [2, 7, 6], [1, 2], [2, 7, 5], [2, 7, 6]]));
""",
        ),
    ],
)
