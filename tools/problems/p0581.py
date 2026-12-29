"""581. Shortest Unsorted Continuous Subarray"""

PROBLEM = dict(
    num=581,
    slug='shortest-unsorted-continuous-subarray',
    title='Shortest Unsorted Continuous Subarray',
    diff='Medium',
    topic='Array',
    spec=r"""
Find the shortest contiguous subarray that, if sorted, makes the whole array sorted ascending. Return its length.

**Example**
```
[2,6,4,8,10,9,15] → 5   (sort [6,4,8,10,9])
[1,2,3,4]         → 0
[1]               → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`
""",
    test=r"""
static ShortestUnsortedSubarray solution;

TEST(examples) {
    expectEqual(5, solution.findUnsortedSubarray({2, 6, 4, 8, 10, 9, 15}));
    expectEqual(0, solution.findUnsortedSubarray({1, 2, 3, 4}));
    expectEqual(0, solution.findUnsortedSubarray({1}));
    expectEqual(4, solution.findUnsortedSubarray({1, 3, 2, 2, 2}));
    expectEqual(2, solution.findUnsortedSubarray({2, 1}));
    expectEqual(0, solution.findUnsortedSubarray({2, 2, 2}));
}
""",
    versions=[
        dict(
            name='Compare with a sorted copy',
            idea='Sort a copy; the first and last positions that differ bound the subarray.',
            approach=r"""
**Sort and diff.** Positions where the array already matches its sorted version can stay; the answer spans from the first mismatch to the
last.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class ShortestUnsortedSubarray {
public:
    int findUnsortedSubarray(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi && nums[lo] == sorted[lo]) ++lo;
        while (hi >= lo && nums[hi] == sorted[hi]) --hi;
        return hi - lo + 1;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(nums) {
  const s = nums.slice().sort((a, b) => a - b); let lo = 0, hi = nums.length - 1;
  A.step('Sort a copy.', A.arr('nums', nums), A.arr('sorted', s));
  while (lo <= hi && nums[lo] === s[lo]) lo++;
  A.step(`First mismatch from the left: index ${lo}.`, A.arr('nums', nums, { hl: { [lo]: 'bad' } }), A.arr('sorted', s, { hl: { [lo]: 'bad' } }));
  while (hi >= lo && nums[hi] === s[hi]) hi--;
  A.step(`First mismatch from the right: index ${hi}.`, A.arr('nums', nums, { hl: { [lo]: 'bad', [hi]: 'bad' } }), A.arr('sorted', s, { hl: { [lo]: 'bad', [hi]: 'bad' } }));
  A.step(`Length ${hi - lo + 1}.`, A.arr('nums', nums, { range: [lo, hi] }), A.text('Result', hi - lo + 1, 'ok'));
}
A.scenario('Example', '[2,6,4,8,10,9,15]', () => run([2, 6, 4, 8, 10, 9, 15]));
""",
        ),
        dict(
            name='Two passes with running max and min',
            idea='The right end is the last element smaller than the maximum before it; the left end is the first element bigger than the minimum after it.',
            approach=r"""
**Running extremes.** Left to right, track the maximum so far: any element smaller than it is out of place, so the last such index is the
right end. Right to left, track the minimum so far: the last index (going left) bigger than it is the left end.

* Time: **O(n)** — two passes.
* Space: **O(1)**.
""",
            code=r"""
class ShortestUnsortedSubarray {
public:
    int findUnsortedSubarray(const std::vector<int>& nums) {
        int n = std::ssize(nums), end = -1, start = 0;
        int max = INT_MIN, min = INT_MAX;
        for (int i = 0; i < n; ++i) {
            max = std::max(max, nums[i]);
            if (nums[i] < max) end = i;
        }
        for (int i = n - 1; i >= 0; --i) {
            min = std::min(min, nums[i]);
            if (nums[i] > min) start = i;
        }
        return end == -1 ? 0 : end - start + 1;
    }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length; let max = -Infinity, min = Infinity, end = -1, start = 0;
  A.step('Pass 1, left to right: an element smaller than the max before it is out of place. The last one is the right end.', A.arr('nums', nums));
  for (let i = 0; i < n; i++) { max = Math.max(max, nums[i]); if (nums[i] < max) end = i; }
  A.step(end === -1 ? 'Nothing is smaller than an earlier value: already sorted.' : `Right end: index ${end} (${nums[end]} < max ${max} before it).`, A.arr('nums', nums, end >= 0 ? { hl: { [end]: 'bad' } } : {}), A.vars({ end }));
  if (end === -1) { A.step('Length 0.', A.text('Result', 0, 'ok')); return; }
  for (let i = n - 1; i >= 0; i--) { min = Math.min(min, nums[i]); if (nums[i] > min) start = i; }
  A.step(`Pass 2, right to left: an element bigger than the min after it is out of place. Left end: index ${start}.`, A.arr('nums', nums, { hl: { [start]: 'bad', [end]: 'bad' } }), A.vars({ start, end }));
  A.step(`Sorting nums[${start}..${end}] fixes everything: length ${end - start + 1}.`, A.arr('nums', nums, { range: [start, end] }), A.text('Result', end - start + 1, 'ok'));
}
A.scenario('Example', '[2,6,4,8,10,9,15]', () => run([2, 6, 4, 8, 10, 9, 15]));
A.scenario('Duplicates', '[1,3,2,2,2]', () => run([1, 3, 2, 2, 2]));
""",
        ),
    ],
)
