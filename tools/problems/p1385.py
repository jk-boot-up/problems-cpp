"""1385. Find the Distance Value Between Two Arrays"""

PROBLEM = dict(
    num=1385,
    slug='find-the-distance-value-between-two-arrays',
    title='Find the Distance Value Between Two Arrays',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Return the number of elements `x` in `arr1` for which no element `y` in `arr2` satisfies `|x - y| <= d`.

**Example**
```
[4,5,8], [10,9,1,8], d = 2         → 2
[1,4,2,3], [-4,-3,6,10,20,30], d = 3 → 2
```

**Constraints**
* up to `500` elements each
""",
    test=r"""
static DistanceValue solution;

TEST(examples) {
    expectEqual(2, solution.findTheDistanceValue({4, 5, 8}, {10, 9, 1, 8}, 2));
    expectEqual(2, solution.findTheDistanceValue({1, 4, 2, 3}, {-4, -3, 6, 10, 20, 30}, 3));
    expectEqual(1, solution.findTheDistanceValue({2, 1, 100, 3}, {-5, -2, 10, -3, 7}, 6));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Look for a close element in the whole second array.',
            approach=r"""
**Brute force.** Stop at the first element that is close enough.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class DistanceValue {
public:
    int findTheDistanceValue(const std::vector<int>& arr1, const std::vector<int>& arr2, int d) {
        int count = 0;
        for (int x : arr1) {
            int j = 0;
            while (j < std::ssize(arr2) && std::abs(x - arr2[j]) > d) ++j;
            if (j == std::ssize(arr2)) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b, d) {
  let c = 0; A.step(`Distances up to ${d} are too close.`, A.arr('arr1', a), A.arr('arr2', b)); a.forEach((x, i) => { const j = b.findIndex(y => Math.abs(x - y) <= d), o = j < 0; if (o) c++; A.step(o ? `${x}: every element is more than ${d} away.` : `${x}: ${b[j]} is only ${Math.abs(x - b[j])} away.`, A.arr('arr1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('distance', b.map(y => Math.abs(x - y)), { hl: { [j]: 'bad' } }), A.vars({ count: c })); }); A.step(`Distance value ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('One is too close', 'd = 2', () => run([4, 5, 8], [10, 9, 1, 8], 2));
""",
        ),
        dict(
            name='Closest element by bisection',
            idea='In the sorted second array, only the neighbours of the search position can be close enough.',
            approach=r"""
**Lower bound.** Sort `arr2`. For `x`, find the first element that is at least `x - d`. If it does not exist or is above `x + d`, nothing lies in the interval.

* Time: **O((n + m) log m)** — sorting and one search per element.
* Space: **O(m)** — the sorted copy.
""",
            code=r"""
class DistanceValue {
public:
    int findTheDistanceValue(const std::vector<int>& arr1, const std::vector<int>& arr2, int d) {
        std::vector<int> sorted = arr2;
        std::sort(sorted.begin(), sorted.end());
        int count = 0;
        for (int x : arr1) {
            int lo = 0, hi = std::ssize(sorted);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (sorted[mid] >= x - d) hi = mid;
                else lo = mid + 1;
            }
            if (lo == std::ssize(sorted) || sorted[lo] > x + d) ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, b, d) {
  const s = b.slice().sort((x, y) => x - y); let c = 0; A.step('Sort the second array.', A.arr('arr1', a), A.arr('arr2, sorted', s)); a.forEach((x, i) => { let l = 0, h = s.length; while (l < h) { const m = (l + h) >> 1; if (s[m] >= x - d) h = m; else l = m + 1; } const o = l === s.length || s[l] > x + d; if (o) c++; A.step(`${x}: the first element from ${x - d} on is ${l < s.length ? s[l] : 'missing'}${l < s.length ? (o ? `, above ${x + d}` : ', close enough') : ''}.`, A.arr('arr1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('arr2, sorted', s, { hl: { [l]: 'cur' } }), A.vars({ count: c })); }); A.step(`Distance value ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two elements count', 'd = 3', () => run([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3));
A.scenario('One is too close', 'd = 2', () => run([4, 5, 8], [10, 9, 1, 8], 2));
""",
        ),
    ],
)
