"""452. Minimum Number of Arrows to Burst Balloons"""

PROBLEM = dict(
    num=452,
    slug='minimum-number-of-arrows-to-burst-balloons',
    title='Minimum Number of Arrows to Burst Balloons',
    diff='Medium',
    topic='Intervals',
    spec=r"""
Balloons are horizontal intervals `points[i] = [xstart, xend]` on a wall. A vertical arrow shot at `x` bursts every balloon with
`xstart <= x <= xend`. Return the **minimum** number of arrows needed to burst all balloons.

**Example 1**
```
Input:  points = [[10,16],[2,8],[1,6],[7,12]]
Output: 2   (shoot at x = 6 and x = 11)
```

**Example 2**
```
Input:  points = [[1,2],[3,4],[5,6],[7,8]]
Output: 4
```

**Example 3**
```
Input:  points = [[1,2],[2,3],[3,4],[4,5]]
Output: 2
```

**Constraints**
* `1 <= points.length <= 10^5`; `-2^31 <= xstart < xend <= 2^31 - 1`
""",
    test=r"""
static MinimumArrows solution;

TEST(overlapping) { expectEqual(2, solution.findMinArrowShots({{10, 16}, {2, 8}, {1, 6}, {7, 12}})); }

TEST(disjoint) { expectEqual(4, solution.findMinArrowShots({{1, 2}, {3, 4}, {5, 6}, {7, 8}})); }

TEST(touching) { expectEqual(2, solution.findMinArrowShots({{1, 2}, {2, 3}, {3, 4}, {4, 5}})); }

TEST(extremeValues) {
    expectEqual(2, solution.findMinArrowShots({{-2147483646, -2147483645}, {2147483646, 2147483647}}));
}
""",
    versions=[
        dict(
            name='Shrink the common part',
            idea='Sort by start and keep the area that hits all balloons of the group.',
            approach=r"""
**Intersection.** The balloons of a group share an area; its right end is the smallest right end so far. If the next balloon begins behind it, a new arrow is needed. This is the counterpart to sorting by the end.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — stack of the sort; the input is sorted in place.
""",
            code=r"""
class MinimumArrows {
public:
    int findMinArrowShots(std::vector<std::vector<int>> points) {
        std::stable_sort(points.begin(), points.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int arrows = 1, end = points[0][1];
        for (const std::vector<int>& p : points) {
            if (p[0] > end) {
                ++arrows;
                end = p[1];
            } else {
                end = std::min(end, p[1]);
            }
        }
        return arrows;
    }
};
""",
            tc='nlogn',
            sc='logn',
            trace=r"""
function run(P) {
  P = P.slice().sort((a, b) => a[0] - b[0]); const N = P.map(p => `${p[0]}–${p[1]}`); let k = 1, s = P[0][0], e = P[0][1]; A.step('Sort by start.', A.arr('balloons', N)); P.forEach((p, i) => { const o = p[0] > e; if (o) { k++; s = p[0]; e = p[1]; } else { s = p[0]; e = Math.min(e, p[1]); } A.step(i === 0 ? `The group begins with ${N[0]}.` : o ? `${N[i]} begins too late: arrow ${k}.` : `${N[i]} fits: the common part is now ${s}–${e}.`, A.arr('balloons', N, { hl: { [i]: o ? 'alt' : 'ok' } }), A.vars({ arrows: k, 'common part': `${s}–${e}` })); }); A.step(`${k} arrows.`, A.text('Result', k, 'ok'));
}
A.scenario('Two groups', '[[10,16],[2,8],[1,6],[7,12]]', () => run([[10, 16], [2, 8], [1, 6], [7, 12]]));
A.scenario('Touching ends', '[[1,2],[2,3],[3,4],[4,5]]', () => run([[1, 2], [2, 3], [3, 4], [4, 5]]));
""",
        ),
        dict(
            name='Greedy by end point',
            idea='Sort balloons by right edge; shoot at the first right edge and skip every balloon that arrow already pierces.',
            approach=r"""
**Greedy.** Sort by end. Shoot the first arrow at the smallest end: it is as far right as possible while still hitting that balloon.
Every balloon starting at or before the arrow is burst. The first balloon starting after it needs a new arrow at its end.
Compare with `<`, not with a subtraction, to avoid overflow.

* Time: **O(n log n)** — sorting; the sweep is linear.
* Space: **O(log n)** — the sort's recursion stack.
""",
            code=r"""
class MinimumArrows {
public:
    int findMinArrowShots(const std::vector<std::vector<int>>& points) {
        std::vector<std::vector<int>> p = points;
        std::stable_sort(p.begin(), p.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int arrows = 1;
        int x = p[0][1];
        for (int i = 1; i < std::ssize(p); ++i) {
            if (p[i][0] > x) {
                ++arrows;
                x = p[i][1];
            }
        }
        return arrows;
    }
};
""",
            trace=r"""
function run(pts) {
  const s = pts.map(x => x.slice()).sort((a, b) => a[1] - b[1]);
  const lo = Math.min(...s.map(p => p[0])), hi = Math.max(...s.map(p => p[1]));
  const grid = (x, hl) => s.map((p, r) => { const row = []; for (let c = lo; c <= hi; c++) row.push(''); return row; });
  const ghl = (shots, cur) => { const o = []; s.forEach((p, r) => { const hit = shots.some(x => x >= p[0] && x <= p[1]); for (let c = p[0]; c <= p[1]; c++) o.push([`${r},${c - lo}`, shots.includes(c) && c <= p[1] && c >= p[0] ? 'alt' : r === cur ? 'cur' : hit ? 'ok' : 'sel']); }); return o; };
  const lab = s.map(p => `[${p}]`);
  let x = s[0][1], arrows = 1; const shots = [x];
  A.step('Sort the balloons by their right edge. Each row is a balloon; the columns are x positions.', A.grid('balloons (x from ' + lo + ')', grid(), { hl: ghl([], -1) }), A.arr('sorted by end', lab));
  A.step(`Shoot the first arrow at x = ${x}, the smallest right edge. Green balloons are burst.`, A.grid('balloons (x from ' + lo + ')', grid(), { hl: ghl(shots, 0) }), A.vars({ arrows, lastArrow: x }));
  for (let i = 1; i < s.length; i++) {
    if (s[i][0] > x) { x = s[i][1]; arrows++; shots.push(x); A.step(`[${s[i]}] starts after ${shots[shots.length - 2]}, so it needs a new arrow at x = ${x}.`, A.grid('balloons (x from ' + lo + ')', grid(), { hl: ghl(shots, i) }), A.vars({ arrows, lastArrow: x })); }
    else A.step(`[${s[i]}] starts at or before ${x}, so the arrow at ${x} already bursts it.`, A.grid('balloons (x from ' + lo + ')', grid(), { hl: ghl(shots, i) }), A.vars({ arrows, lastArrow: x }));
  }
  A.step(`${arrows} arrow${arrows > 1 ? 's' : ''} at x = ${shots.join(', ')} burst every balloon.`, A.text('Result', arrows, 'ok'));
}
A.scenario('Overlapping balloons', '[[10,16],[2,8],[1,6],[7,12]]', () => run([[10, 16], [2, 8], [1, 6], [7, 12]]));
A.scenario('Touching edges', '[[1,2],[2,3],[3,4],[4,5]]', () => run([[1, 2], [2, 3], [3, 4], [4, 5]]));
""",
        ),
    ],
)
