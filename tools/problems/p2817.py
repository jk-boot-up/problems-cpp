"""2817. Minimum Absolute Difference Between Elements With Constraint"""

PROBLEM = dict(
    num=2817,
    slug='minimum-absolute-difference-between-elements-with-constraint',
    title='Minimum Absolute Difference Between Elements With Constraint',
    diff='Medium',
    topic='Binary Search Tree',
    spec=r"""
Return the smallest absolute difference between two elements of `nums` whose indices are at least `x` apart.

**Example**
```
[4,3,2,4], x = 2     → 0
[5,3,2,10,15], x = 1 → 1
[1,2,3,4], x = 3     → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= x < nums.length`
""",
    test=r"""
static MinDifferenceWithDistance solution;

TEST(examples) {
    expectEqual(0, solution.minAbsoluteDifference({4, 3, 2, 4}, 2));
    expectEqual(1, solution.minAbsoluteDifference({5, 3, 2, 10, 15}, 1));
    expectEqual(3, solution.minAbsoluteDifference({1, 2, 3, 4}, 3));
    expectEqual(0, solution.minAbsoluteDifference({7}, 0));
}
""",
    versions=[
        dict(
            name='All pairs',
            idea='Compare every two elements that are far enough apart.',
            approach=r"""
**Brute force.** For each `i`, try every `j >= i + x`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class MinDifferenceWithDistance {
public:
    int minAbsoluteDifference(const std::vector<int>& nums, int x) {
        int best = INT_MAX;
        std::vector<int> a = nums;
        for (int i = 0; i < std::ssize(a); ++i)
            for (int j = i + x; j < std::ssize(a); ++j) best = std::min(best, std::abs(a[i] - a[j]));
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, x) {
  let b = Infinity; A.step(`Compare all pairs with distance ${x} or more.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + x; j < a.length; j++) { const d = Math.abs(a[i] - a[j]), w = d < b; if (w) b = d; A.step(`|${a[i]} − ${a[j]}| = ${d}${w ? ', new best' : ''}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Distance two', '[4,9,2,15,8], x = 2', () => run([4, 9, 2, 15, 8], 2));
""",
        ),
        dict(
            name='Sorted set that lags behind',
            idea='Only add an element to the set once it is x positions back, then look up its nearest values.',
            approach=r"""
**Delayed insertion.** When index `i` is handled, the `std::set` holds exactly the values at indices up to `i - x`: all allowed partners on the left. The closest one is either the largest value `<= nums[i]` or the smallest `>= nums[i]`.

* Time: **O(n log n)** — one insertion and two lookups per element.
* Space: **O(n)** — the set.
""",
            code=r"""
class MinDifferenceWithDistance {
public:
    int minAbsoluteDifference(const std::vector<int>& nums, int x) {
        std::set<int> allowed;
        int best = INT_MAX;
        for (int i = x; i < std::ssize(nums); ++i) {
            allowed.insert(nums[i - x]);
            int v = nums[i];
            auto above = allowed.lower_bound(v);
            if (above != allowed.end()) best = std::min(best, *above - v);
            if (above != allowed.begin()) best = std::min(best, v - *std::prev(above));
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, x) {
  const s = []; let b = Infinity; A.step(`Partners must be at least ${x} positions away.`, A.arr('nums', a)); for (let i = x; i < a.length; i++) { s.push(a[i - x]); s.sort((p, q) => p - q); const f = s.filter(v => v <= a[i]).at(-1), c = s.find(v => v >= a[i]), d = Math.min(f === undefined ? Infinity : a[i] - f, c === undefined ? Infinity : c - a[i]); b = Math.min(b, d); A.step(`Add ${a[i - x]} to the set. Nearest to ${a[i]}: ${[f, c].filter((v, k, z) => v !== undefined && z.indexOf(v) === k).join(' and ')}, difference ${d}.`, A.arr('nums', a, { hl: { [i - x]: 'sel', [i]: 'cur' } }), A.arr('sorted set', s, { noIdx: true, hl: Object.fromEntries(s.map((v, k) => [k, v === f || v === c ? 'ok' : ''])) }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Distance two', '[4,9,2,15,8,3], x = 2', () => run([4, 9, 2, 15, 8, 3], 2));
A.scenario('Neighbours allowed', '[5,3,2,10,15], x = 1', () => run([5, 3, 2, 10, 15], 1));
""",
        ),
    ],
)
