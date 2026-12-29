"""674. Longest Continuous Increasing Subsequence"""

PROBLEM = dict(
    num=674,
    slug='longest-continuous-increasing-subsequence',
    title='Longest Continuous Increasing Subsequence',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the length of the longest strictly increasing **contiguous** subarray.

**Example**
```
[1,3,5,4,7] → 3,   [2,2,2,2,2] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`
""",
    test=r"""
static LongestContinuousIncreasing solution;

TEST(examples) {
    expectEqual(3, solution.findLengthOfLCIS({1, 3, 5, 4, 7}));
    expectEqual(1, solution.findLengthOfLCIS({2, 2, 2, 2, 2}));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='Go on from each place as long as the numbers increase.',
            approach=r"""
**Brute force.** The parts of the same run are walked through again for each start.

* Time: **O(n²)** — for increasing numbers.
* Space: **O(1)**
""",
            code=r"""
class LongestContinuousIncreasing {
public:
    int findLengthOfLCIS(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int end = start + 1;
            while (end < std::ssize(nums) && nums[end] > nums[end - 1]) ++end;
            best = std::max(best, end - start);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Begin at each place.', A.arr('nums', a)); a.forEach((_, s) => { let e = s + 1; while (e < a.length && a[e] > a[e - 1]) e++; const n = e - s > b; b = Math.max(b, e - s); A.step(`From ${s}: length ${e - s}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [s, e - 1], hl: { [s]: n ? 'ok' : 'cur', ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '[1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
A.scenario('Equal numbers', '[2,2,2,2]', () => run([2, 2, 2, 2]));
""",
        ),
        dict(
            name='Running length',
            idea='Extend the current strictly increasing run or restart it; keep the longest.',
            approach=r"""
**One pass.** `run = nums[i] > nums[i-1] ? run + 1 : 1`; track the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class LongestContinuousIncreasing {
public:
    int findLengthOfLCIS(const std::vector<int>& nums) {
        int run = 1, best = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            run = nums[i] > nums[i - 1] ? run + 1 : 1;
            best = std::max(best, run);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let run = 1, best = 1;
  for (let i = 1; i < a.length; i++) { run = a[i] > a[i - 1] ? run + 1 : 1; best = Math.max(best, run); A.step(a[i] > a[i - 1] ? `${a[i]} > ${a[i - 1]}: the run grows to ${run}.` : `${a[i]} ≤ ${a[i - 1]}: restart the run.`, A.arr('nums', a, { range: [i - run + 1, i], hl: { [i]: a[i] > a[i - 1] ? 'ok' : 'bad' } }), A.vars({ run, best })); }
  A.step(`Longest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [1,3,5,4,7]', () => run([1, 3, 5, 4, 7]));
""",
        ),
    ],
)
