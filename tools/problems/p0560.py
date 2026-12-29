"""560. Subarray Sum Equals K"""

PROBLEM = dict(
    num=560,
    slug='subarray-sum-equals-k',
    title='Subarray Sum Equals K',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
Return the number of contiguous subarrays of `nums` whose sum equals `k`.

**Example**
```
nums = [1,1,1], k = 2 → 2,   nums = [1,2,3], k = 3 → 2
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`; `-1000 <= nums[i] <= 1000`
""",
    test=r"""
static SubarraySumEqualsK solution;

TEST(examples) {
    expectEqual(2, solution.subarraySum({1, 1, 1}, 2));
    expectEqual(2, solution.subarraySum({1, 2, 3}, 3));
}

TEST(negatives) { expectEqual(4, solution.subarraySum({1, -1, 1, -1}, 0)); }
""",
    versions=[
        dict(
            name='Extend every start',
            idea='Add numbers one by one from each start index.',
            approach=r"""
**Brute force with a running sum.** For a fixed start, each step to the right adds only one number. Do not stop at a match, because negative numbers and zeros can produce further ones.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class SubarraySumEqualsK {
public:
    int subarraySum(const std::vector<int>& nums, int k) {
        int count = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int sum = 0;
            for (int end = start; end < std::ssize(nums); ++end) {
                sum += nums[end];
                if (sum == k) ++count;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let c = 0; A.step(`Search the sum ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0; for (let j = i; j < a.length; j++) { s += a[j]; const o = s === k; if (o) c++; A.step(`${i} to ${j}: sum ${s}${o ? ', a match' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: o ? 'ok' : 'cur' } }), A.vars({ sum: s, count: c })); } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('With negatives', 'k = 0', () => run([1, -1, 1, -1], 0));
A.scenario('Positive numbers', 'k = 3', () => run([1, 2, 3], 3));
""",
        ),
        dict(
            name='Prefix sums + hash map',
            idea='A subarray sums to k when two prefix sums differ by k; count earlier prefix sums in a hash map.',
            approach=r"""
**Prefix-sum counting.** Let `sum` be the running total. A subarray ending here sums to `k` when an earlier prefix equals `sum - k`. Keep
how many times each prefix sum occurred in a `MyHashMap` (starting with `0 → 1`). Negative numbers make a sliding window impossible.

* Time: **O(n)** — one pass with O(1) map operations.
* Space: **O(n)** — the map.
""",
            code=r"""
class SubarraySumEqualsK {
public:
    int subarraySum(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> seen;
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            count += seen.getOrDefault(sum - k, 0);
            ++seen[sum];
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, k) {
  const seen = new Map([[0, 1]]); let sum = 0, count = 0;
  A.step(`Running total so far. A subarray ending here sums to ${k} exactly when an earlier running total equals (current − ${k}).`, A.arr('nums', a), A.hashTable('prefix sum → times seen', seen), A.vars({ sum, count }));
  a.forEach((x, i) => {
    sum += x; const hits = seen.get(sum - k) || 0; count += hits;
    seen.set(sum, (seen.get(sum) || 0) + 1);
    A.step(`Add ${x}: total ${sum}. Look up ${sum} − ${k} = ${sum - k}: seen ${hits} time${hits === 1 ? '' : 's'}, so ${hits} new subarray${hits === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('prefix sum → times seen', seen, { hl: sum - k }), A.vars({ sum, count }));
  });
  A.step(`${count} subarrays sum to ${k}.`, A.text('Result', count, 'ok'));
}
A.scenario('With negatives', 'nums = [1,-1,1,-1], k = 0', () => run([1, -1, 1, -1], 0));
A.scenario('Classic', 'nums = [1,2,3], k = 3', () => run([1, 2, 3], 3));
""",
        ),
    ],
)
