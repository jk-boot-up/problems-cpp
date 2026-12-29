"""1552. Magnetic Force Between Two Balls"""

PROBLEM = dict(
    num=1552,
    slug='magnetic-force-between-two-balls',
    title='Magnetic Force Between Two Balls',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Put `m` balls into baskets at different `position`s so that the smallest distance between any two balls is as large as possible. Return that distance.

**Example**
```
[1,2,3,4,7], m = 3              → 3
[5,4,3,2,1,1000000000], m = 2   → 999999999
```

**Constraints**
* `2 <= m <= position.length <= 10^5`
""",
    test=r"""
static MagneticForce solution;

TEST(examples) {
    expectEqual(3, solution.maxDistance({1, 2, 3, 4, 7}, 3));
    expectEqual(999999999, solution.maxDistance({5, 4, 3, 2, 1, 1000000000}, 2));
    expectEqual(1, solution.maxDistance({1, 2, 3}, 3));
    expectEqual(5, solution.maxDistance({79, 74, 57, 22}, 4));
}
""",
    versions=[
        dict(
            name='Try every distance downwards',
            idea='Start from the largest possible distance and go down until the balls fit.',
            approach=r"""
**Linear search.** The same greedy check, for one distance after another.

* Time: **O(n · R)** — up to `R` distances.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MagneticForce {
public:
    int maxDistance(std::vector<int> position, int m) {
        std::sort(position.begin(), position.end());
        for (int d = (position.back() - position[0]) / (m - 1);; --d) {
            int placed = 1, last = position[0];
            for (int p : position) {
                if (p - last >= d) {
                    ++placed;
                    last = p;
                }
            }
            if (placed >= m) return d;
        }
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(p, m) {
  p = p.slice().sort((a, b) => a - b); A.step('Sort the baskets.', A.arr('position', p)); for (let d = Math.floor((p.at(-1) - p[0]) / (m - 1)); ; d--) { const u = [0]; p.forEach((x, i) => { if (x - p[u.at(-1)] >= d) u.push(i); }); const ok = u.length >= m; A.step(`Distance ${d}: ${u.length} of ${m} balls fit.`, A.arr('position', p, { hl: Object.fromEntries(u.map(i => [i, ok ? 'ok' : 'bad'])) })); if (ok) { A.step(`${d} is the largest that works.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Four balls', '[2,5,9,14,20,31], m = 4', () => run([2, 5, 9, 14, 20, 31], 4));
""",
        ),
        dict(
            name='Binary search on the distance',
            idea='If the balls fit with distance d, they fit with any smaller distance too.',
            approach=r"""
**Greedy check.** Sort the baskets. For a distance `d`, put the first ball in the first basket and every next one in the first basket at least `d` further. If `m` balls fit, try a larger distance.

* Time: **O(n log n + n log R)** — sorting, then a check per probe of the range `R`.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MagneticForce {
public:
    int maxDistance(std::vector<int> position, int m) {
        std::sort(position.begin(), position.end());
        int lo = 1, hi = (position.back() - position[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(position, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    bool fits(const std::vector<int>& position, int m, int distance) {
        int placed = 1, last = position[0];
        for (int p : position) {
            if (p - last < distance) continue;
            ++placed;
            last = p;
        }
        return placed >= m;
    }
};
""",
            trace=r"""
function run(p, m) {
  p = p.slice().sort((a, b) => a - b); let lo = 1, hi = Math.floor((p.at(-1) - p[0]) / (m - 1)); A.step(`Sort the baskets. ${m} balls can be at most ${hi} apart.`, A.arr('position', p), A.vars({ low: lo, high: hi })); while (lo < hi) { const d = (lo + hi + 1) >> 1; const u = [0]; p.forEach((x, i) => { if (x - p[u.at(-1)] >= d) u.push(i); }); const ok = u.length >= m; A.step(`Distance ${d}: ${u.length} ball${u.length > 1 ? 's' : ''} fit. ${ok ? 'Try more.' : 'Too few: try less.'}`, A.arr('position', p, { hl: Object.fromEntries(u.map(i => [i, ok ? 'ok' : 'bad'])) }), A.vars({ low: lo, high: hi })); if (ok) lo = d; else hi = d - 1; } A.step(`Only ${lo} is left.`, A.vars({ low: lo, high: hi })); A.step(`Largest smallest distance: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Three balls', '[1,2,3,4,7], m = 3', () => run([1, 2, 3, 4, 7], 3));
A.scenario('Four balls', '[2,5,9,14,20,31], m = 4', () => run([2, 5, 9, 14, 20, 31], 4));
""",
        ),
    ],
)
