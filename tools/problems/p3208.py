"""3208. Alternating Groups II"""

PROBLEM = dict(
    num=3208,
    slug='alternating-groups-ii',
    title='Alternating Groups II',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
`colors` is a circle of red (0) and blue (1) tiles. Count the groups of `k` neighbouring tiles whose colours alternate.

**Example**
```
[0,1,0,1,0], k = 3     → 3
[0,1,0,0,1,0,1], k = 6 → 2
[1,1,0,1], k = 4       → 0
```

**Constraints**
* `3 <= k <= colors.length <= 10^5`
""",
    test=r"""
static AlternatingGroups solution;

TEST(examples) {
    expectEqual(3, solution.numberOfAlternatingGroups({0, 1, 0, 1, 0}, 3));
    expectEqual(2, solution.numberOfAlternatingGroups({0, 1, 0, 0, 1, 0, 1}, 6));
    expectEqual(0, solution.numberOfAlternatingGroups({1, 1, 0, 1}, 4));
    expectEqual(4, solution.numberOfAlternatingGroups({0, 1, 0, 1}, 3));
}
""",
    versions=[
        dict(
            name='Check every group',
            idea='Test the k tiles from each start.',
            approach=r"""
**Brute force.** For each start, compare all neighbours inside the group.

* Time: **O(n · k)** — up to `k - 1` comparisons per start.
* Space: **O(1)**
""",
            code=r"""
class AlternatingGroups {
public:
    int numberOfAlternatingGroups(const std::vector<int>& colors, int k) {
        int n = std::ssize(colors), groups = 0;
        for (int i = 0; i < n; ++i) {
            int length = 1;
            while (length < k && colors[(i + length) % n] != colors[(i + length - 1) % n]) ++length;
            if (length == k) ++groups;
        }
        return groups;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(c, k) {
  const n = c.length; let g = 0; A.step(`Check ${k} tiles from every start.`, A.arr('tiles', c)); for (let i = 0; i < n; i++) { let l = 1; while (l < k && c[(i + l) % n] !== c[(i + l - 1) % n]) l++; const ok = l === k; if (ok) g++; const hl = {}; for (let j = 0; j < l; j++) hl[(i + j) % n] = ok ? 'ok' : 'sel'; if (!ok) hl[(i + l) % n] = 'bad'; A.step(`From ${i}: ${ok ? 'all neighbours differ' : `equal neighbours after ${l} tile${l > 1 ? 's' : ''}`}.`, A.arr('tiles', c, { hl }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Across the border', '[0,1,0,1,0], k = 3', () => run([0, 1, 0, 1, 0], 3));
""",
        ),
        dict(
            name='Length of the alternating run',
            idea='Walk around the circle and count each position where the current run has at least k tiles.',
            approach=r"""
**One run counter.** Go `k - 1` tiles beyond the end, so that groups across the border are complete. If a tile differs from the one before, the run grows, otherwise it restarts at 1. Whenever it is at least `k`, one group ends here.

* Time: **O(n + k)** — one pass around the circle and a bit more.
* Space: **O(1)**
""",
            code=r"""
class AlternatingGroups {
public:
    int numberOfAlternatingGroups(const std::vector<int>& colors, int k) {
        int n = std::ssize(colors), run = 1, groups = 0;
        for (int i = 1; i < n + k - 1; ++i) {
            run = colors[i % n] != colors[(i - 1) % n] ? run + 1 : 1;
            if (run >= k) ++groups;
        }
        return groups;
    }
};
""",
            trace=r"""
function run(c, k) {
  const n = c.length, e = [...c, ...c.slice(0, k - 1)]; let r = 1, g = 0; A.step(`Repeat the first ${k - 1} tiles at the end to close the circle.`, A.arr('tiles', e, { range: [0, n - 1] })); for (let i = 1; i < e.length; i++) { r = e[i] !== e[i - 1] ? r + 1 : 1; if (r >= k) g++; A.step(e[i] === e[i - 1] ? 'Same colour as before: the run restarts.' : `The colour changes: run of ${r}${r >= k ? `, a group of ${k} ends here` : ''}.`, A.arr('tiles', e, { range: [i - Math.min(r, k) + 1, i], hl: { [i]: r >= k ? 'ok' : 'cur' } }), A.vars({ run: r, groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Across the border', '[0,1,0,1,0], k = 3', () => run([0, 1, 0, 1, 0], 3));
A.scenario('Long groups', '[0,1,0,0,1,0,1], k = 6', () => run([0, 1, 0, 0, 1, 0, 1], 6));
""",
        ),
    ],
)
