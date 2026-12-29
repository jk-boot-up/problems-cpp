"""303. Range Sum Query - Immutable"""

PROBLEM = dict(
    num=303,
    slug='range-sum-query-immutable',
    title='Range Sum Query - Immutable',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
Implement `NumArray`:

* `NumArray(vector<int> nums)`
* `int sumRange(int left, int right)` — the sum of `nums[left..right]` inclusive.

**Example**
```
nums = [-2,0,3,-5,2,-1]
sumRange(0,2) → 1, sumRange(2,5) → -1, sumRange(0,5) → -3
```

**Constraints**
* `1 <= nums.length <= 10^4`, up to `10^4` queries
""",
    test=r"""
TEST(example) {
    NumArray a({-2, 0, 3, -5, 2, -1});
    expectEqual(1, a.sumRange(0, 2));
    expectEqual(-1, a.sumRange(2, 5));
    expectEqual(-3, a.sumRange(0, 5));
    expectEqual(3, a.sumRange(2, 2));
}
""",
    versions=[
        dict(
            name='Add for each question',
            idea='Go through the range each time.',
            approach=r"""
**No preparation.** This is good for few questions or if the numbers change often.

* Time: **O(n)** — for `sumRange`; the constructor takes O(1).
* Space: **O(1)** — only a reference to the array.
""",
            code=r"""
class NumArray {
    std::vector<int> nums;

public:
    explicit NumArray(const std::vector<int>& nums) : nums(nums) {}

    int sumRange(int left, int right) {
        int sum = 0;
        for (int i = left; i <= right; ++i) sum += nums[i];
        return sum;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, Q) {
  A.step('Keep the numbers as they are.', A.arr('nums', a)); for (const [l, r] of Q) { let s = 0; for (let i = l; i <= r; i++) { s += a[i]; A.step(`sumRange(${l}, ${r}): add ${a[i]}.`, A.arr('nums', a, { range: [l, r], hl: { [i]: 'cur' } }), A.vars({ sum: s })); } A.step(`sumRange(${l}, ${r}) = ${s}.`, A.arr('nums', a, { range: [l, r] }), A.text('Returned', s, 'ok')); }
}
A.scenario('Two overlapping questions', 'ranges 0–2 and 2–5', () => run([-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5]]));
""",
        ),
        dict(
            name='Prefix sums',
            idea='Precompute prefix sums once; any range sum is the difference of two prefixes.',
            approach=r"""
**Prefix sums.** Store `prefix[i] = nums[0] + … + nums[i-1]` with `prefix[0] = 0`. Then
`sumRange(l, r) = prefix[r + 1] - prefix[l]`.

* Time: **O(1)** — per query, after O(n) setup.
* Space: **O(n)** — the prefix array.
""",
            code=r"""
class NumArray {
    std::vector<int> prefix;

public:
    explicit NumArray(const std::vector<int>& nums) {
        prefix = std::vector<int>(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) prefix[i + 1] = prefix[i] + nums[i];
    }

    int sumRange(int left, int right) { return prefix[right + 1] - prefix[left]; }
};
""",
            trace=r"""
function run(nums, qs) {
  const p = [0]; nums.forEach(v => p.push(p[p.length - 1] + v));
  A.step('Build prefix sums once: prefix[i] is the sum of the first i numbers.', A.arr('nums', nums), A.arr('prefix', p));
  qs.forEach(([l, r]) => A.step(`sumRange(${l}, ${r}) = prefix[${r + 1}] − prefix[${l}] = ${p[r + 1]} − ${p[l]} = ${p[r + 1] - p[l]}.`, A.arr('nums', nums, { range: [l, r] }), A.arr('prefix', p, { hl: { [r + 1]: 'ok', [l]: 'bad' } })));
  A.step('Each query costs two lookups, however long the range.', A.vars({ queries: qs.length }));
}
A.scenario('Example', '[-2,0,3,-5,2,-1]', () => run([-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5], [0, 5]]));
""",
        ),
    ],
)
