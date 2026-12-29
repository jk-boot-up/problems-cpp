"""1200. Minimum Absolute Difference"""

PROBLEM = dict(
    num=1200,
    slug='minimum-absolute-difference',
    title='Minimum Absolute Difference',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Given distinct integers `arr`, return every pair `[a, b]` with `a < b` whose difference is the minimum over all pairs, in ascending order.

**Example**
```
[4,2,1,3]                   → [[1,2],[2,3],[3,4]]
[1,3,6,10,15]               → [[1,3]]
[3,8,-10,23,19,-4,-14,27]   → [[-14,-10],[19,23],[23,27]]
```

**Constraints**
* `2 <= arr.length <= 10^5`, `-10^6 <= arr[i] <= 10^6`
""",
    test=r"""
static MinimumAbsDifference solution;

TEST(examples) {
    expectEqual({{1, 2}, {2, 3}, {3, 4}}, solution.minimumAbsDifference({4, 2, 1, 3}));
    expectEqual({{1, 3}}, solution.minimumAbsDifference({1, 3, 6, 10, 15}));
    expectEqual({{-14, -10}, {19, 23}, {23, 27}}, solution.minimumAbsDifference({3, 8, -10, 23, 19, -4, -14, 27}));
}
""",
    versions=[
        dict(
            name='Compare every pair',
            idea='Compute the difference of all pairs, keep those equal to the minimum, and sort them.',
            approach=r"""
**Brute force.** Check all `n(n-1)/2` pairs, resetting the list on a smaller difference. Sort the surviving pairs at the end.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the answer.
""",
            code=r"""
class MinimumAbsDifference {
public:
    std::vector<std::vector<int>> minimumAbsDifference(const std::vector<int>& arr) {
        std::vector<std::vector<int>> pairs;
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                auto [lo, hi] = std::minmax(arr[i], arr[j]);
                if (hi - lo < best) {
                    best = hi - lo;
                    pairs.clear();
                }
                if (hi - lo == best) pairs.push_back({lo, hi});
            }
        }
        std::sort(pairs.begin(), pairs.end());
        return pairs;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  let best = Infinity, out = []; A.step('Compare every pair of numbers.', A.arr('arr', a));
  for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const lo = Math.min(a[i], a[j]), hi = Math.max(a[i], a[j]), g = hi - lo; if (g < best) { best = g; out = []; } if (g === best) out.push([lo, hi]); A.step(`${hi} − ${lo} = ${g}. Smallest so far: ${best}.`, A.arr('arr', a, { hl: { [i]: 'cur', [j]: g === best ? 'ok' : 'sel' } }), A.arr('pairs', out.map(p => `[${p}]`), { noIdx: true })); }
  out.sort((x, y) => x[0] - y[0]); A.step('Sort the pairs that reached the minimum.', A.arr('Result', out.map(p => `[${p}]`), { noIdx: true }));
}
A.scenario('Consecutive numbers', '[4,2,1,3]', () => run([4, 2, 1, 3]));
A.scenario('One pair', '[1,3,6,10,15]', () => run([1, 3, 6, 10, 15]));
""",
        ),
        dict(
            name='Sort and compare neighbours',
            idea='After sorting, the closest pairs are always neighbours.',
            approach=r"""
**Only neighbours matter.** In sorted order, two numbers that are not adjacent have another number between them, so their gap is larger than some
neighbour gap. Scan neighbours; when a smaller gap appears, throw the collected pairs away and start again.

* Time: **O(n log n)** — sorting dominates.
* Space: **O(n)** — the sorted copy and the answer.
""",
            code=r"""
class MinimumAbsDifference {
public:
    std::vector<std::vector<int>> minimumAbsDifference(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> pairs;
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(a); ++i) {
            int gap = a[i] - a[i - 1];
            if (gap < best) {
                best = gap;
                pairs.clear();
            }
            if (gap == best) pairs.push_back({a[i - 1], a[i]});
        }
        return pairs;
    }
};
""",
            trace=r"""
function run(arr) {
  const a = arr.slice().sort((x, y) => x - y); let best = Infinity, out = [];
  A.step('Sort, so the closest numbers sit next to each other.', A.arr('arr', arr), A.arr('sorted', a));
  for (let i = 1; i < a.length; i++) { const g = a[i] - a[i - 1]; let say; if (g < best) { best = g; out = [`[${a[i - 1]},${a[i]}]`]; say = 'a new minimum: start the list again.'; } else if (g === best) { out.push(`[${a[i - 1]},${a[i]}]`); say = 'equal to the minimum: add the pair.'; } else say = 'larger: ignore.'; A.step(`${a[i]} − ${a[i - 1]} = ${g}, ${say}`, A.arr('sorted', a, { hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.arr('pairs', out, { noIdx: true }), A.vars({ minimum: best })); }
  A.step(`Pairs with difference ${best}: ${out.join(', ')}.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Consecutive numbers', '[4,2,1,3]', () => run([4, 2, 1, 3]));
A.scenario('With negatives', '8 numbers', () => run([3, 8, -10, 23, 19, -4, -14, 27]));
""",
        ),
    ],
)
