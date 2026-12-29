"""593. Valid Square"""

PROBLEM = dict(
    num=593,
    slug='valid-square',
    title='Valid Square',
    diff='Medium',
    topic='Math',
    spec=r"""
Four points are given in any order. Return whether they form a square with sides of positive length.

**Example**
```
[0,0], [1,1], [1,0], [0,1]   → true
[0,0], [1,1], [1,0], [0,12]  → false
[1,0], [-1,0], [0,1], [0,-1] → true
```

**Constraints**
* coordinates from `-10^4` to `10^4`
""",
    test=r"""
static ValidSquare solution;

TEST(examples) {
    expectTrue(solution.validSquare({0, 0}, {1, 1}, {1, 0}, {0, 1}));
    expectFalse(solution.validSquare({0, 0}, {1, 1}, {1, 0}, {0, 12}));
    expectTrue(solution.validSquare({1, 0}, {-1, 0}, {0, 1}, {0, -1}));
    expectFalse(solution.validSquare({0, 0}, {0, 0}, {0, 0}, {0, 0}));
    expectFalse(solution.validSquare({0, 0}, {2, 1}, {4, 0}, {2, -1}));
}
""",
    versions=[
        dict(
            name='Sort the points',
            idea='After sorting, it is known which points are neighbours.',
            approach=r"""
**Fixed roles.** Sort by `x`, then by `y`. In a square, the first and the last point are opposite each other, and so are the two in the middle. All four sides must be equal and both diagonals too: a rhombus with equal diagonals is a square.

* Time: **O(1)** — sorting four points and six distances.
* Space: **O(1)**
""",
            code=r"""
class ValidSquare {
public:
    bool validSquare(const std::vector<int>& p1, const std::vector<int>& p2, const std::vector<int>& p3,
                     const std::vector<int>& p4) {
        std::vector<std::vector<int>> p = {p1, p2, p3, p4};
        std::stable_sort(p.begin(), p.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] < b[1];
        });
        int side = square(p[0], p[1]);
        return side > 0 && side == square(p[1], p[3]) && side == square(p[3], p[2]) && side == square(p[2], p[0]) &&
               square(p[0], p[3]) == square(p[1], p[2]);
    }

private:
    int square(const std::vector<int>& a, const std::vector<int>& b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(P) {
  P = P.slice(); A.step('Points in any order.', A.arr('points', P.map(p => `(${p})`), { noIdx: true })); P.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const X = P.map(p => p[0]), Y = P.map(p => p[1]), m = Math.max(Math.max(...X) - Math.min(...X), Math.max(...Y) - Math.min(...Y)) || 1, N = P.map(([x, y], i) => ({ id: i, label: i, x: 70 + 160 * (x - Math.min(...X)) / m, y: 200 - 160 * (y - Math.min(...Y)) / m })), E = [], d = (i, j) => (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2; A.step('Sorted by x, then by y.', A.arr('points', P.map(p => `(${p})`)), A.graph('points', N, E)); const S = [[0, 1], [1, 3], [3, 2], [2, 0]]; for (const [i, j] of S) { E.push([i, j, d(i, j)]); A.step(`Side ${i}–${j}: ${d(i, j)}.`, A.graph('points', N, E, { hl: { [i]: 'cur', [j]: 'cur' } })); if (d(i, j) !== d(0, 1)) { A.step('The sides differ.', A.text('Result', false, 'bad')); return; } } const o = d(0, 3) === d(1, 2); A.step(`Diagonals: ${d(0, 3)} and ${d(1, 2)}.`, A.graph('points', N, [...E, [0, 3, d(0, 3)], [1, 2, d(1, 2)]])); A.step(o ? 'A square.' : 'Only a rhombus.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned square', '4 points', () => run([[1, 0], [-1, 0], [0, 1], [0, -1]]));
A.scenario('Rhombus', '4 points', () => run([[0, 0], [2, 1], [4, 0], [2, -1]]));
""",
        ),
        dict(
            name='Six squared distances',
            idea='A square has four equal sides and two diagonals whose square is twice as large.',
            approach=r"""
**Without order and roots.** Compute the squares of all six distances. Four points form a square exactly if four of them equal the smallest one, `s > 0`, and the other two equal `2s`.

* Time: **O(1)** — six distances.
* Space: **O(1)**
""",
            code=r"""
class ValidSquare {
public:
    bool validSquare(const std::vector<int>& p1, const std::vector<int>& p2, const std::vector<int>& p3,
                     const std::vector<int>& p4) {
        std::vector<int> d = {square(p1, p2), square(p1, p3), square(p1, p4),
                              square(p2, p3), square(p2, p4), square(p3, p4)};
        std::sort(d.begin(), d.end());
        return d[0] > 0 && d[0] == d[3] && d[4] == 2 * d[0] && d[5] == 2 * d[0];
    }

private:
    int square(const std::vector<int>& a, const std::vector<int>& b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
};
""",
            trace=r"""
function run(P) {
  const X = P.map(p => p[0]), Y = P.map(p => p[1]), m = Math.max(Math.max(...X) - Math.min(...X), Math.max(...Y) - Math.min(...Y)) || 1, N = P.map(([x, y], i) => ({ id: i, label: `${x},${y}`, x: 70 + 160 * (x - Math.min(...X)) / m, y: 200 - 160 * (y - Math.min(...Y)) / m })), E = [], D = []; A.step('Four points.', A.graph('points', N, [])); for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) { const d = (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2; E.push([i, j, d]); D.push(d); A.step(`Squared distance between (${P[i]}) and (${P[j]}): ${d}.`, A.graph('points', N, E, { hl: { [i]: 'cur', [j]: 'cur' } }), A.arr('squared distances', D, { noIdx: true })); } D.sort((a, b) => a - b); const o = D[0] > 0 && D[3] === D[0] && D[4] === 2 * D[0] && D[5] === 2 * D[0]; A.step(o ? `Four times ${D[0]}, twice ${2 * D[0]}.` : `Needed: four times ${D[0]} and twice ${2 * D[0]}.`, A.arr('sorted', D, { noIdx: true, hl: Object.fromEntries(D.map((d, i) => [i, d === (i < 4 ? D[0] : 2 * D[0]) ? 'ok' : 'bad'])) }), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned square', '4 points', () => run([[1, 0], [-1, 0], [0, 1], [0, -1]]));
A.scenario('Rhombus', '4 points', () => run([[0, 0], [1, 2], [2, 0], [1, -2]]));
""",
        ),
    ],
)
