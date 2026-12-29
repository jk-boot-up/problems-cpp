"""149. Max Points on a Line"""

PROBLEM = dict(
    num=149,
    slug='max-points-on-a-line',
    title='Max Points on a Line',
    diff='Hard',
    topic='Math',
    spec=r"""
Given an array of distinct `points[i] = [x, y]`, return the maximum number of points that lie on the same straight line.

**Example**
```
[[1,1],[2,2],[3,3]] → 3
[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] → 4
```

**Constraints**
* `1 <= points.length <= 300`; `-10^4 <= x, y <= 10^4`; all points are distinct.
""",
    test=r"""
static MaxPointsOnALine solution;

TEST(diagonal) { expectEqual(3, solution.maxPoints({{1, 1}, {2, 2}, {3, 3}})); }

TEST(mixed) { expectEqual(4, solution.maxPoints({{1, 1}, {3, 2}, {5, 3}, {4, 1}, {2, 3}, {1, 4}})); }

TEST(verticalAndSingle) {
    expectEqual(3, solution.maxPoints({{0, 0}, {0, 5}, {0, -3}, {1, 1}}));
    expectEqual(1, solution.maxPoints({{7, 7}}));
}
""",
    versions=[
        dict(
            name='Test every line',
            idea='Draw a line through each pair and count the points on it.',
            approach=r"""
**Brute force.** Three points are on a line if the cross product of the two directions is 0. This needs no division, so there are no rounding errors.

* Time: **O(n³)** — all pairs with all further points.
* Space: **O(1)**
""",
            code=r"""
class MaxPointsOnALine {
public:
    int maxPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), best = std::min(n, 2);
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                long long dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int count = 2;
                for (int k = j + 1; k < n; ++k)
                    if (dx * (points[k][1] - points[i][1]) == dy * (points[k][0] - points[i][0])) ++count;
                best = std::max(best, count);
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(P) {
  const n = P.length, N = P.map(p => `${p[0]},${p[1]}`); let b = Math.min(n, 2); A.step('Each pair defines a line.', A.arr('points', N), A.vars({ best: b })); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const dx = P[j][0] - P[i][0], dy = P[j][1] - P[i][1], K = []; for (let k = j + 1; k < n; k++) if (dx * (P[k][1] - P[i][1]) === dy * (P[k][0] - P[i][0])) K.push(k); const c = K.length + 2, m = c > b; b = Math.max(b, c); A.step(`(${N[i]}) and (${N[j]}): ${K.length ? `${K.map(k => `(${N[k]})`).join(' and ')} on the same line, ${c} points${m ? ', a new maximum' : ''}` : 'no later point on this line'}.`, A.arr('points', N, { hl: { [i]: 'cur', [j]: 'cur', ...Object.fromEntries(K.map(k => [k, 'ok'])) } }), A.vars({ best: b })); } A.step(`At most ${b} points on a line.`, A.text('Result', b, 'ok'));
}
A.scenario('Six points', 'four on one line', () => run([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]));
A.scenario('Vertical line', 'three above each other', () => run([[0, 0], [0, 5], [0, -3], [1, 1]]));
""",
        ),
        dict(
            name='Slope counting per anchor',
            idea='Fix each point and count the others by exact slope (a reduced fraction) in a hash map.',
            approach=r"""
**Exact slopes.** For each anchor point `i`, compute `dx, dy` to every later point, divide both by `gcd(|dx|, |dy|)` and normalize the
sign (so `(1,2)` and `(-1,-2)` match, and vertical lines become `(0,1)`). Count slopes in a `MyHashMap`; the best line through `i`
has `1 + max count` points. Using fractions avoids floating-point errors.

* Time: **O(n² log C)** — n²/2 pairs, each with a gcd on coordinates up to C.
* Space: **O(n)** — the slope map for one anchor.
""",
            code=r"""
class MaxPointsOnALine {
public:
    int maxPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), best = 1;
        for (int i = 0; i < n; ++i) {
            MyHashMap<long long, int> slopes;
            for (int j = i + 1; j < n; ++j) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = gcd(std::abs(dx), std::abs(dy));
                dx /= g;
                dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }
                long long key = (static_cast<long long>(dx) << 32) | (dy & 0xffffffffLL);
                best = std::max(best, 1 + ++slopes[key]);
            }
        }
        return best;
    }

private:
    static int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
""",
            trace=r"""
function run(pts) {
  const gcd = (a, b) => (b ? gcd(b, a % b) : a);
  const nodes = pts.map(([x, y], i) => ({ id: i, label: `${x},${y}`, x: 40 + x * 55, y: 300 - y * 55 }));
  let best = 1, bestEdges = [];
  A.step('Fix one point at a time and group the others by the exact slope from it.', A.graph('points', nodes, []));
  for (let i = 0; i < pts.length; i++) {
    const m = new Map(), groups = new Map();
    for (let j = i + 1; j < pts.length; j++) {
      let dx = pts[j][0] - pts[i][0], dy = pts[j][1] - pts[i][1]; const g = gcd(Math.abs(dx), Math.abs(dy)); dx /= g; dy /= g;
      if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
      const key = `${dy}/${dx}`; m.set(key, (m.get(key) || 0) + 1); (groups.get(key) || groups.set(key, []).get(key)).push(j);
    }
    if (!m.size) continue;
    const [bk, bc] = [...m].sort((a, b) => b[1] - a[1])[0];
    if (bc + 1 > best) { best = bc + 1; bestEdges = groups.get(bk).map(j => [i, j, '', 'ok']); }
    A.step(`Anchor (${pts[i]}): the most common slope is ${bk}, shared by ${bc} other point${bc > 1 ? 's' : ''}, giving a line of ${bc + 1}. Best so far: ${best}.`, A.graph('points', nodes, groups.get(bk).map(j => [i, j, '', 'cur']), { hl: { [i]: 'cur', ...Object.fromEntries(groups.get(bk).map(j => [j, 'sel'])) } }), A.hashTable('slope → count', m, { hl: bk }));
  }
  A.step(`At most ${best} points lie on one line.`, A.graph('points', nodes, bestEdges), A.text('Result', best, 'ok'));
}
A.scenario('Six points', '[[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]', () => run([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]));
""",
        ),
    ],
)
