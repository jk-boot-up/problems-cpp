"""523. Continuous Subarray Sum"""

PROBLEM = dict(
    num=523,
    slug='continuous-subarray-sum',
    title='Continuous Subarray Sum',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Return `true` if `nums` has a contiguous subarray of length **at least 2** whose sum is a multiple of `k` (0 counts as a multiple).

**Example**
```
nums = [23,2,4,6,7], k = 6  → true   ([2,4])
nums = [23,2,6,4,7], k = 6  → true   (whole array, 42)
nums = [23,2,6,4,7], k = 13 → false
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`, `1 <= k <= 2^31 - 1`
""",
    test=r"""
static ContinuousSubarraySum solution;

TEST(examples) {
    expectTrue(solution.checkSubarraySum({23, 2, 4, 6, 7}, 6));
    expectTrue(solution.checkSubarraySum({23, 2, 6, 4, 7}, 6));
    expectFalse(solution.checkSubarraySum({23, 2, 6, 4, 7}, 13));
}

TEST(edgeCases) {
    expectFalse(solution.checkSubarraySum({0}, 1));
    expectTrue(solution.checkSubarraySum({0, 0}, 1));
    expectTrue(solution.checkSubarraySum({5, 0, 0, 0}, 3));
    expectFalse(solution.checkSubarraySum({1, 0}, 2));
    expectFalse(solution.checkSubarraySum({1'000'000'000, 1'000'000'000, 1'000'000'000}, INT_MAX));
}
""",
    versions=[
        dict(
            name='Test all parts',
            idea='Extend each start and check the remainder of the sum.',
            approach=r"""
**Brute force.** Only parts with at least two numbers count. The sum is kept as a remainder, so it cannot overflow.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
""",
            code=r"""
class ContinuousSubarraySum {
public:
    bool checkSubarraySum(const std::vector<int>& nums, int k) {
        for (int start = 0; start < std::ssize(nums); ++start) {
            long long rest = nums[start] % k;
            for (int end = start + 1; end < std::ssize(nums); ++end) {
                rest = (rest + nums[end] % k) % k;
                if (rest == 0) return true;
            }
        }
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  A.step(`Which part with two or more numbers is divisible by ${k}?`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = a[i]; for (let j = i + 1; j < a.length; j++) { s += a[j]; const o = s % k === 0; A.step(`${i} to ${j}: sum ${s}, remainder ${s % k}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'bad' } }), A.vars({ sum: s, remainder: s % k })); if (o) { A.step('Found.', A.text('Result', true, 'ok')); return; } } } A.step('No part works.', A.text('Result', false, 'bad'));
}
A.scenario('Found', '[23,2,4,6,7], k = 6', () => run([23, 2, 4, 6, 7], 6));
A.scenario('Not found', '[23,2,6,4,7], k = 13', () => run([23, 2, 6, 4, 7], 13));
""",
        ),
        dict(
            name='Prefix remainders in a hash map',
            idea='Two prefix sums with the same remainder mod k bracket a subarray whose sum is a multiple of k.',
            approach=r"""
**Same remainder.** If `prefix[j] % k == prefix[i] % k` then `nums[i..j-1]` sums to a multiple of `k`. Record the **earliest** index of
each remainder in a `MyHashMap` (remainder 0 at index -1, for subarrays starting at 0); if a remainder repeats at least two positions
later, return `true`. Use `long long` because the running value plus `nums[i]` can pass `2^31`.

* Time: **O(n)** — one map access per number.
* Space: **O(min(n, k))** — distinct remainders.
""",
            code=r"""
class ContinuousSubarraySum {
public:
    bool checkSubarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<long long, int> first;
        first[0LL] = -1;
        long long mod = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            mod = (mod + nums[i]) % k;
            std::optional<int> j = first.get(mod);
            if (!j.has_value()) first[mod] = i;
            else if (i - (*j) >= 2) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(nums, k) {
  const first = new Map([[0, -1]]); let mod = 0;
  A.step(`Remainder 0 is "seen" before the array starts (index −1). Equal remainders mod ${k} bracket a multiple of ${k}.`, A.arr('nums', nums), A.hashTable('remainder → first index', first));
  for (let i = 0; i < nums.length; i++) {
    mod = (mod + nums[i]) % k;
    if (!first.has(mod)) { first.set(mod, i); A.step(`Prefix through index ${i} has remainder ${mod}. New: remember index ${i}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.hashTable('remainder → first index', first, { hl: mod })); continue; }
    const j = first.get(mod);
    if (i - j >= 2) { A.step(`Remainder ${mod} was first seen at index ${j}. nums[${j + 1}..${i}] sums to a multiple of ${k}.`, A.arr('nums', nums, { range: [j + 1, i] }), A.hashTable('remainder → first index', first, { hl: mod }), A.text('Result', 'true', 'ok')); return; }
    A.step(`Remainder ${mod} repeats, but only one element apart (index ${j}): too short.`, A.arr('nums', nums, { hl: { [i]: 'bad' } }), A.hashTable('remainder → first index', first, { hl: mod }));
  }
  A.step('No remainder repeated far enough apart.', A.text('Result', 'false', 'bad'));
}
A.scenario('Found', '[23,2,4,6,7], k = 6', () => run([23, 2, 4, 6, 7], 6));
A.scenario('Not found', '[23,2,6,4,7], k = 13', () => run([23, 2, 6, 4, 7], 13));
""",
        ),
    ],
)
