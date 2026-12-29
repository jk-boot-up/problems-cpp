"""546. Remove Boxes"""

PROBLEM = dict(
    num=546,
    slug='remove-boxes',
    title='Remove Boxes',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
In each round remove `k >= 1` neighbouring boxes of one colour for `k * k` points. Return the maximum total for removing all boxes.

**Example**
```
[1,3,2,2,2,3,4,3,1] → 23
[1,1,1]             → 9
```

**Constraints**
* `1 <= boxes.length <= 100`
""",
    test=r"""
static RemoveBoxes solution;

TEST(examples) {
    expectEqual(23, solution.removeBoxes({1, 3, 2, 2, 2, 3, 4, 3, 1}));
    expectEqual(9, solution.removeBoxes({1, 1, 1}));
    expectEqual(1, solution.removeBoxes({1}));
    expectEqual(5, solution.removeBoxes({1, 2, 1}));
    expectEqual(11, solution.removeBoxes({1, 2, 1, 3, 1}));
}
""",
    versions=[
        dict(
            name='Try every removal',
            idea='Remove each group in turn and solve what is left.',
            approach=r"""
**Brute force.** Every maximal group of equal boxes can go next. Recurse on the remaining boxes and take the best total.

* Time: **O(n!)** — the order of up to n groups.
* Space: **O(n²)** — one copy of the boxes per level.
""",
            code=r"""
class RemoveBoxes {
public:
    int removeBoxes(const std::vector<int>& boxes) {
        int best = 0;
        for (int i = 0, j; i < std::ssize(boxes); i = j) {
            j = i;
            while (j < std::ssize(boxes) && boxes[j] == boxes[i]) ++j;
            std::vector<int> rest(std::ssize(boxes) - (j - i));
            std::copy_n(boxes.begin(), i, rest.begin());
            std::copy_n(boxes.begin() + j, std::ssize(boxes) - j, rest.begin() + i);
            best = std::max(best, (j - i) * (j - i) + removeBoxes(rest));
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(b) {
  let calls = 0; A.step('Try each group as the next one to remove.', A.arr('boxes', b));
  const f = (x, d) => { calls++; if (!x.length) return 0; const o = []; for (let i = 0, j; i < x.length; i = j) { j = i; while (j < x.length && x[j] === x[i]) j++; o.push([i, j, (j - i) ** 2 + f([...x.slice(0, i), ...x.slice(j)], d + 1)]); } const m = o.reduce((p, q) => q[2] > p[2] ? q : p); if (x.length > 1) A.step(`With [${x}]: best is to remove [${x.slice(m[0], m[1])}] first, total ${m[2]}.`, A.arr('remaining', x, { hl: Object.fromEntries(x.map((_, i) => [i, i >= m[0] && i < m[1] ? 'ok' : ''])) }), A.vars({ calls })); return m[2]; };
  const r = f(b, 0); A.step(`Maximum: ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Clear the middle first', '[1,2,1,3]', () => run([1, 2, 1, 3]));
""",
        ),
        dict(
            name='Interval DP with a carried group',
            idea='Remember how many boxes of the same colour wait to the left of the interval, ready to be removed with its first box.',
            approach=r"""
**State (l, r, k).** `best(l, r, k)` is the most points for `boxes[l..r]` when `k` boxes of colour `boxes[l]` are attached to the left. Either remove these `k + 1` boxes now, or first clear the boxes between `l` and a later box `m` of the same colour, so that the group grows to `k + 1`
and joins `m`.

* Time: **O(n⁴)** — n³ states with up to n choices for `m`.
* Space: **O(n³)** — the memo.
""",
            code=r"""
class RemoveBoxes {
    std::vector<int> boxes;
    std::vector<std::vector<std::vector<int>>> memo;

public:
    int removeBoxes(const std::vector<int>& boxes) {
        int n = std::ssize(boxes);
        this->boxes = boxes;
        memo = std::vector<std::vector<std::vector<int>>>(n, std::vector<std::vector<int>>(n, std::vector<int>(n)));
        return best(0, n - 1, 0);
    }

private:
    int best(int l, int r, int k) {
        if (l > r) return 0;
        if (memo[l][r][k] > 0) return memo[l][r][k];
        int start = l, group = k;
        while (l < r && boxes[l + 1] == boxes[l]) {
            // equal neighbours always go together
            ++l;
            ++k;
        }
        int points = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 1; m <= r; ++m)
            if (boxes[m] == boxes[l]) points = std::max(points, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        return memo[start][r][group] = points;
    }
};
""",
            trace=r"""
function run(b) {
  const memo = {}; const f = (l, r, k) => { if (l > r) return { p: 0, d: [] }; const key = `${l},${r},${k}`; if (memo[key]) return memo[key]; const idx = [l]; const x = f(l + 1, r, 0); let B = { p: (k + 1) ** 2 + x.p, m: -1, x }; for (let m = l + 1; m <= r; m++) if (b[m] === b[l]) { const y = f(l + 1, m - 1, 0), z = f(m, r, k + 1); if (y.p + z.p > B.p) B = { p: y.p + z.p, m, y, z }; } return (memo[key] = B); };
  const T = f(0, b.length - 1, 0); A.step('Should a box go now, or wait for more of its colour?', A.arr('boxes', b)); const left = new Set(b.map((_, i) => i)); let sum = 0;
  const play = (l, r, g) => { if (l > r) return; const s = f(l, r, g.length); if (s.m < 0) { const G = [...g, l]; sum += G.length ** 2; A.step(`Remove ${G.length} box${G.length > 1 ? 'es' : ''} of colour ${b[l]}: ${G.length}² = ${G.length ** 2} points.`, A.arr('boxes', b.map((x, i) => left.has(i) ? x : ''), { hl: Object.fromEntries(G.map(i => [i, 'ok'])) }), A.vars({ points: sum })); G.forEach(i => left.delete(i)); play(l + 1, r, []); } else { A.step(`Box ${l} (colour ${b[l]}) waits for box ${s.m}: clear what is between them first.`, A.arr('boxes', b.map((x, i) => left.has(i) ? x : ''), { range: [l, s.m], hl: { [l]: 'cur', [s.m]: 'cur' } }), A.vars({ points: sum })); play(l + 1, s.m - 1, []); play(s.m, r, [...g, l]); } };
  play(0, b.length - 1, []); A.step(`Maximum: ${T.p} points, from ${Object.keys(memo).length} solved states.`, A.text('Result', T.p, 'ok'));
}
A.scenario('LeetCode example', '[1,3,2,2,2,3,4,3,1]', () => run([1, 3, 2, 2, 2, 3, 4, 3, 1]));
A.scenario('Clear the middle first', '[1,2,1,3,1]', () => run([1, 2, 1, 3, 1]));
""",
        ),
    ],
)
