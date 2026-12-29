"""475. Heaters"""

PROBLEM = dict(
    num=475,
    slug='heaters',
    title='Heaters',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
All heaters share one warming radius. Given the positions of `houses` and `heaters` on a line, return the smallest radius that warms every house.

**Example**
```
houses = [1,2,3],   heaters = [2]    → 1
houses = [1,2,3,4], heaters = [1,4]  → 1
houses = [1,5],     heaters = [2]    → 3
```

**Constraints**
* up to `3 * 10^4` houses and heaters
""",
    test=r"""
static Heaters solution;

TEST(examples) {
    expectEqual(1, solution.findRadius({1, 2, 3}, {2}));
    expectEqual(1, solution.findRadius({1, 2, 3, 4}, {1, 4}));
    expectEqual(3, solution.findRadius({1, 5}, {2}));
    expectEqual(0, solution.findRadius({1, 2, 3}, {3, 2, 1}));
    expectEqual(9, solution.findRadius({1, 10}, {10}));
}
""",
    versions=[
        dict(
            name='Check every heater for every house',
            idea='Compute the distance to all heaters and keep the smallest.',
            approach=r"""
**Direct definition.** The answer is the maximum over houses of the minimum over heaters of the distance.

* Time: **O(m · n)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class Heaters {
public:
    int findRadius(const std::vector<int>& houses, const std::vector<int>& heaters) {
        int radius = 0;
        for (int h : houses) {
            int nearest = INT_MAX;
            for (int x : heaters) nearest = std::min(nearest, std::abs(x - h));
            radius = std::max(radius, nearest);
        }
        return radius;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  let R = 0; A.step('Measure from every house to every heater.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { const d = b.map(x => Math.abs(x - h)), m = Math.min(...d); R = Math.max(R, m); A.step(`House ${h}: distances ${d.join(', ')}; nearest ${m}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('distances', d, { hl: { [d.indexOf(m)]: 'ok' } }), A.vars({ radius: R })); });
  A.step(`Radius: ${R}.`, A.text('Result', R, 'ok'));
}
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
""",
        ),
        dict(
            name='Binary search per house',
            idea='Sort only the heaters and look up the neighbours of each house.',
            approach=r"""
**Closest neighbours.** `std::lower_bound` gives the position where the house would be inserted among the sorted heaters. Only the heaters just before and after it matter.

* Time: **O((m + n) log n)** — sorting the heaters and one search per house.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class Heaters {
public:
    int findRadius(const std::vector<int>& houses, std::vector<int> heaters) {
        std::sort(heaters.begin(), heaters.end());
        int radius = 0;
        for (int h : houses) {
            auto at = std::lower_bound(heaters.begin(), heaters.end(), h);  // first heater at or after the house
            int right = at != heaters.end() ? *at - h : INT_MAX;
            int left = at != heaters.begin() ? h - *(at - 1) : INT_MAX;
            radius = std::max(radius, std::min(left, right));
        }
        return radius;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a, b) {
  b.sort((x, y) => x - y); let R = 0; A.step('Sort the heaters.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { let k = b.findIndex(x => x >= h); if (k < 0) k = b.length; const l = k ? h - b[k - 1] : Infinity, r = k < b.length ? b[k] - h : Infinity, m = Math.min(l, r); R = Math.max(R, m); A.step(`House ${h}: ${l < Infinity ? `left heater ${l} away` : 'no heater on the left'}, ${r < Infinity ? `right one ${r} away` : 'none on the right'}. Take ${m}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('heaters', b, { hl: { ...(k ? { [k - 1]: 'sel' } : {}), ...(k < b.length ? { [k]: 'sel' } : {}) } }), A.vars({ radius: R })); });
  A.step(`Radius: ${R}.`, A.text('Result', R, 'ok'));
}
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
""",
        ),
        dict(
            name='Sort and move together',
            idea='Each house needs its nearest heater; in sorted order that heater only moves to the right.',
            approach=r"""
**Nearest heater per house.** Sort both arrays. For each house, move to the next heater while it is at least as close as the current one. The largest of the smallest distances is the radius.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class Heaters {
public:
    int findRadius(std::vector<int> houses, std::vector<int> heaters) {
        std::sort(houses.begin(), houses.end());
        std::sort(heaters.begin(), heaters.end());
        int radius = 0, j = 0;
        for (int h : houses) {
            while (j + 1 < std::ssize(heaters) && std::abs(heaters[j + 1] - h) <= std::abs(heaters[j] - h)) ++j;
            radius = std::max(radius, std::abs(heaters[j] - h));
        }
        return radius;
    }
};
""",
            trace=r"""
function run(a, b) {
  a.sort((x, y) => x - y); b.sort((x, y) => x - y); let j = 0, R = 0; A.step('Sort houses and heaters.', A.arr('houses', a), A.arr('heaters', b));
  a.forEach((h, i) => { let mv = 0; while (j + 1 < b.length && Math.abs(b[j + 1] - h) <= Math.abs(b[j] - h)) { j++; mv++; } const d = Math.abs(b[j] - h); R = Math.max(R, d); A.step(`House ${h}: ${mv ? 'a later heater is closer. ' : ''}Nearest heater ${b[j]}, distance ${d}.`, A.arr('houses', a, { hl: { [i]: 'cur' } }), A.arr('heaters', b, { hl: { [j]: 'ok' } }), A.vars({ radius: R })); });
  A.step(`Radius ${R} warms every house.`, A.text('Result', R, 'ok'));
}
A.scenario('Two heaters', 'houses 1–4', () => run([1, 2, 3, 4], [1, 4]));
A.scenario('Uneven spacing', 'houses 1, 5, 9, 12', () => run([1, 5, 9, 12], [2, 10]));
""",
        ),
    ],
)
