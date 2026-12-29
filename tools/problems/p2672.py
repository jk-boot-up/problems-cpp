"""2672. Number of Adjacent Elements With the Same Color"""

PROBLEM = dict(
    num=2672,
    slug='number-of-adjacent-elements-with-the-same-color',
    title='Number of Adjacent Elements With the Same Color',
    diff='Medium',
    topic='Array',
    spec=r"""
`n` elements start uncoloured (0). Each query `[index, color]` colours one element. Return after each query how many neighbouring pairs have the same colour, not counting uncoloured elements.

**Example**
```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] → [0,1,1,0,2]
n = 1, queries = [[0,100000]]                    → [0]
```

**Constraints**
* up to `10^5` elements and queries
""",
    test=r"""
static AdjacentSameColor solution;

TEST(examples) {
    expectEqual({0, 1, 1, 0, 2}, solution.colorTheArray(4, {{0, 2}, {1, 2}, {3, 1}, {1, 1}, {2, 1}}));
    expectEqual({0}, solution.colorTheArray(1, {{0, 100000}}));
    expectEqual({0, 1, 1}, solution.colorTheArray(2, {{0, 3}, {1, 3}, {1, 3}}));
}
""",
    versions=[
        dict(
            name='Count again after each query',
            idea='Scan the whole array for equal neighbours each time.',
            approach=r"""
**Brute force.** Colour the element and compare all neighbouring pairs.

* Time: **O(n · q)** — a scan per query.
* Space: **O(n)** — the colours.
""",
            code=r"""
class AdjacentSameColor {
public:
    std::vector<int> colorTheArray(int n, const std::vector<std::vector<int>>& queries) {
        std::vector<int> color(n);
        std::vector<int> out(queries.size());
        for (int q = 0; q < std::ssize(queries); ++q) {
            color[queries[q][0]] = queries[q][1];
            for (int i = 1; i < n; ++i)
                if (color[i] != 0 && color[i] == color[i - 1]) ++out[q];
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, Q) {
  const c = new Array(n).fill(0), o = []; A.step('All elements are uncoloured (0).', A.arr('colours', c)); Q.forEach(([i, x]) => { c[i] = x; const hl = {}; let s = 0; for (let k = 1; k < n; k++) if (c[k] && c[k] === c[k - 1]) { s++; hl[k] = hl[k - 1] = 'ok'; } o.push(s); A.step(`Colour ${i} with ${x} and compare all neighbours: ${s} equal pair${s === 1 ? '' : 's'}.`, A.arr('colours', c, { hl }), A.arr('answers', o)); }); A.step('All queries are done.', A.arr('Result', o));
}
A.scenario('Four elements', '5 queries', () => run(4, [[0, 2], [1, 2], [3, 1], [1, 1], [2, 1]]));
""",
        ),
        dict(
            name='Update only the two neighbours',
            idea='A query changes at most two pairs: subtract the old matches and add the new ones.',
            approach=r"""
**Keep a running count.** Only the pairs with the left and the right neighbour can change. If the element had a colour, subtract the pairs that matched it; then set the new colour and add the pairs that match now.

* Time: **O(n + q)** — constant work for each of `q` queries.
* Space: **O(n)** — the colours.
""",
            code=r"""
class AdjacentSameColor {
public:
    std::vector<int> colorTheArray(int n, const std::vector<std::vector<int>>& queries) {
        // a 0 on both sides
        std::vector<int> color(n + 2);
        std::vector<int> out(queries.size());
        int same = 0;
        for (int q = 0; q < std::ssize(queries); ++q) {
            int i = queries[q][0] + 1;
            same -= matches(color, i);
            color[i] = queries[q][1];
            same += matches(color, i);
            out[q] = same;
        }
        return out;
    }

private:
    int matches(const std::vector<int>& color, int i) {
        if (color[i] == 0) return 0;
        return (color[i - 1] == color[i] ? 1 : 0) + (color[i + 1] == color[i] ? 1 : 0);
    }
};
""",
            trace=r"""
function run(n, Q) {
  const c = new Array(n).fill(0), o = []; let s = 0; const m = i => (c[i] ? (c[i - 1] === c[i]) + (c[i + 1] === c[i]) : 0); A.step('All elements are uncoloured (0).', A.arr('colours', c)); Q.forEach(([i, x]) => { const a = m(i); c[i] = x; const b = m(i); s += b - a; o.push(s); A.step(`Colour ${i} with ${x}: ${a} old pair${a === 1 ? '' : 's'} lost, ${b} new. Now ${s}.`, A.arr('colours', c, { hl: { [i]: 'cur', ...(b && c[i - 1] === x ? { [i - 1]: 'ok' } : {}), ...(b && c[i + 1] === x ? { [i + 1]: 'ok' } : {}) } }), A.arr('answers', o)); }); A.step('All queries are done.', A.arr('Result', o));
}
A.scenario('Four elements', '5 queries', () => run(4, [[0, 2], [1, 2], [3, 1], [1, 1], [2, 1]]));
A.scenario('Same colour again', '4 queries', () => run(3, [[0, 3], [2, 3], [1, 3], [1, 3]]));
""",
        ),
    ],
)
