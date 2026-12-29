"""2078. Two Furthest Houses With Different Colors"""

PROBLEM = dict(
    num=2078,
    slug='two-furthest-houses-with-different-colors',
    title='Two Furthest Houses With Different Colors',
    diff='Easy',
    topic='Greedy',
    spec=r"""
`colors[i]` is the color of house `i`. Return the greatest distance between two houses with different colors.

**Example**
```
[1,1,1,6,1,1,1] → 3
[1,8,3,8,3]     → 4
[0,1]           → 1
```

**Constraints**
* `2 <= n <= 100`; at least two colors occur
""",
    test=r"""
static FurthestHouses solution;

TEST(examples) {
    expectEqual(3, solution.maxDistance({1, 1, 1, 6, 1, 1, 1}));
    expectEqual(4, solution.maxDistance({1, 8, 3, 8, 3}));
    expectEqual(1, solution.maxDistance({0, 1}));
    expectEqual(4, solution.maxDistance({2, 3, 2, 2, 5, 2}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Test every pair of houses.',
            approach=r"""
**Brute force.** At most 4950 pairs.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class FurthestHouses {
public:
    int maxDistance(const std::vector<int>& colors) {
        int best = 0;
        for (int i = 0; i < std::ssize(colors); ++i)
            for (int j = i + 1; j < std::ssize(colors); ++j)
                if (colors[i] != colors[j]) best = std::max(best, j - i);
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(c) {
  let b = 0; A.step('For each house, find the farthest one of another color.', A.arr('colors', c)); c.forEach((x, i) => { let j = c.length - 1; while (j > i && c[j] === x) j--; if (j > i) b = Math.max(b, j - i); A.step(j > i ? `House ${i}: the farthest different one is ${j}, distance ${j - i}.` : `House ${i}: no different house on the right.`, A.arr('colors', c, { hl: { [i]: 'cur', ...(j > i ? { [j]: 'ok' } : {}) } }), A.vars({ best: b })); }); A.step(`Greatest distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ends', '[2,3,2,2,5,2]', () => run([2, 3, 2, 2, 5, 2]));
""",
        ),
        dict(
            name='One of the ends takes part',
            idea='The widest pair always contains the first or the last house.',
            approach=r"""
**Why the ends suffice.** If both ends differ, they are the answer. If they have the same color, any house with another color differs from both, and the farther end gives a larger distance than any inner partner. So compare every house with the first and the last one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class FurthestHouses {
public:
    int maxDistance(const std::vector<int>& colors) {
        int last = std::ssize(colors) - 1, best = 0;
        for (int i = 0; i <= last; ++i) {
            if (colors[i] != colors[0]) best = std::max(best, i);
            if (colors[i] != colors[last]) best = std::max(best, last - i);
        }
        return best;
    }
};
""",
            trace=r"""
function run(c) {
  const e = c.length - 1; let b = 0; A.step('Compare each house with both ends.', A.arr('colors', c, { hl: { 0: 'alt', [e]: 'alt' } })); c.forEach((x, i) => { const p = x !== c[0], q = x !== c[e]; if (p) b = Math.max(b, i); if (q) b = Math.max(b, e - i); A.step(p || q ? `House ${i}: ${[p ? `distance ${i} to the first` : '', q ? `distance ${e - i} to the last` : ''].filter(Boolean).join(', ')}.` : `House ${i} has the color of both ends.`, A.arr('colors', c, { hl: { 0: p ? 'ok' : 'alt', [e]: q ? 'ok' : 'alt', [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Greatest distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ends', '[2,3,2,2,5,2]', () => run([2, 3, 2, 2, 5, 2]));
A.scenario('Different ends', '[1,8,3,8,3]', () => run([1, 8, 3, 8, 3]));
""",
        ),
    ],
)
