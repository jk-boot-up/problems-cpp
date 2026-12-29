"""1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts"""

PROBLEM = dict(
    num=1465,
    slug='maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts',
    title='Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts',
    diff='Medium',
    topic='Sorting',
    spec=r"""
A cake of size `h × w` is cut completely at all given horizontal and vertical positions. Return the area of the largest piece modulo `10^9 + 7`.

**Example**
```
h = 5, w = 4, [1,2,4], [1,3] → 4
h = 5, w = 4, [3,1], [1]     → 6
```

**Constraints**
* `2 <= h, w <= 10^9`, up to `10^5` cuts per direction
""",
    test=r"""
static LargestCakePiece solution;

TEST(examples) {
    expectEqual(4, solution.maxArea(5, 4, {1, 2, 4}, {1, 3}));
    expectEqual(6, solution.maxArea(5, 4, {3, 1}, {1}));
    expectEqual(9, solution.maxArea(5, 4, {3}, {3}));
    expectEqual(81, solution.maxArea(1000000000, 1000000000, {2}, {2}));
}
""",
    versions=[
        dict(
            name='Look at every piece',
            idea='Compute the area of all pieces.',
            approach=r"""
**Brute force.** After sorting, go through all pairs of neighbouring horizontal and vertical cuts.

* Time: **O(n · m)** — one area per piece.
* Space: **O(n + m)** — the cut positions with both edges.
""",
            code=r"""
class LargestCakePiece {
public:
    int maxArea(int h, int w, const std::vector<int>& horizontalCuts, const std::vector<int>& verticalCuts) {
        std::vector<int> rows = edges(h, horizontalCuts), cols = edges(w, verticalCuts);
        long long best = 0;
        for (int r = 1; r < std::ssize(rows); ++r) {
            for (int c = 1; c < std::ssize(cols); ++c) {
                best = std::max(best, static_cast<long long>(rows[r] - rows[r - 1]) * (cols[c] - cols[c - 1]));
            }
        }
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    /** The cuts with both edges of the cake, sorted. */
    std::vector<int> edges(int size, std::vector<int> cuts) {
        cuts.push_back(0);
        cuts.push_back(size);
        std::sort(cuts.begin(), cuts.end());
        return cuts;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(h, w, H, V) {
  const s = (z, C) => [0, ...C, z].sort((a, b) => a - b), R = s(h, H), C = s(w, V), G = R.slice(1).map(() => C.slice(1).map(() => '')); let b = 0, k = ''; A.step('Cut positions with both edges.', A.arr('horizontal', R), A.arr('vertical', C)); G.forEach((g, i) => g.forEach((_, j) => { const x = (R[i + 1] - R[i]) * (C[j + 1] - C[j]); G[i][j] = x; if (x > b) { b = x; k = `${i},${j}`; } A.step(`Piece ${R[i + 1] - R[i]} · ${C[j + 1] - C[j]} = ${x}.`, A.grid('areas', G, { hl: { [`${i},${j}`]: 'cur', [k]: 'ok' } }), A.vars({ best: b })); })); A.step(`Largest piece ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several cuts', '5 × 4', () => run(5, 4, [1, 2, 4], [1, 3]));
""",
        ),
        dict(
            name='Largest gap in each direction',
            idea='The largest piece lies between the widest gap of horizontal and the widest gap of vertical cuts.',
            approach=r"""
**Both directions are independent.** Every horizontal strip crosses every vertical one, so the largest height and the largest width appear together in one piece. Sort the cuts and look at neighbouring distances, including both edges. Multiply as `long long` and take the remainder only at the end.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.
""",
            code=r"""
class LargestCakePiece {
public:
    int maxArea(int h, int w, const std::vector<int>& horizontalCuts, const std::vector<int>& verticalCuts) {
        return static_cast<int>(static_cast<long long>(widest(h, horizontalCuts)) * widest(w, verticalCuts) %
                                1'000'000'007);
    }

private:
    int widest(int size, const std::vector<int>& cuts) {
        std::vector<int> sorted = cuts;
        std::sort(sorted.begin(), sorted.end());
        int best = size - sorted.back(), before = 0;
        for (int cut : sorted) {
            best = std::max(best, cut - before);
            before = cut;
        }
        return best;
    }
};
""",
            trace=r"""
function run(h, w, H, V) {
  A.step(`The cake is ${h} high and ${w} wide.`, A.arr('horizontal cuts', H), A.arr('vertical cuts', V)); const f = (s, C, n) => { const a = [0, ...C.slice().sort((x, y) => x - y), s]; let b = 0; A.step(`Sort the ${n} cuts and add both edges.`, A.arr(n, a)); for (let i = 1; i < a.length; i++) { const d = a[i] - a[i - 1]; b = Math.max(b, d); A.step(`From ${a[i - 1]} to ${a[i]}: ${d}.`, A.arr(n, a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ widest: b })); } return b; }; const x = f(h, H, 'horizontal'), y = f(w, V, 'vertical'), r = Number(BigInt(x) * BigInt(y) % 1000000007n); A.step(`${x} · ${y} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Several cuts', '5 × 4', () => run(5, 4, [1, 2, 4], [1, 3]));
A.scenario('Unsorted cuts', '9 × 8', () => run(9, 8, [6, 2], [7, 1, 3]));
""",
        ),
    ],
)
