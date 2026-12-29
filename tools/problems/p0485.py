"""485. Max Consecutive Ones"""

PROBLEM = dict(
    num=485,
    slug='max-consecutive-ones',
    title='Max Consecutive Ones',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the maximum number of consecutive `1`s in a binary array.

**Example**
```
[1,1,0,1,1,1] → 3,   [1,0,1,1,0,1] → 2
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static MaxConsecutiveOnes solution;

TEST(examples) {
    expectEqual(3, solution.findMaxConsecutiveOnes({1, 1, 0, 1, 1, 1}));
    expectEqual(2, solution.findMaxConsecutiveOnes({1, 0, 1, 1, 0, 1}));
    expectEqual(0, solution.findMaxConsecutiveOnes({0}));
}
""",
    versions=[
        dict(
            name='Count from each index',
            idea='Start at every index and count until a zero appears.',
            approach=r"""
**Brute force.** The ones in a block are counted again for each start inside the block.

* Time: **O(n²)** — for an array of ones only.
* Space: **O(1)**
""",
            code=r"""
class MaxConsecutiveOnes {
public:
    int findMaxConsecutiveOnes(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int end = start;
            while (end < std::ssize(nums) && nums[end] == 1) ++end;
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
  let b = 0; A.step('Count the ones from every start.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let e = i; while (a[e] === 1) e++; const n = e - i > b; b = Math.max(b, e - i); A.step(`From ${i}: ${e - i} one${e - i === 1 ? '' : 's'}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(e - i).keys()].map(k => [i + k, n ? 'ok' : 'sel'])), ...(e < a.length ? { [e]: 'bad' } : {}) } }), A.vars({ best: b })); } A.step(`Longest block: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two blocks', '[1,1,0,1,1,1]', () => run([1, 1, 0, 1, 1, 1]));
A.scenario('No one', '[0,0,0]', () => run([0, 0, 0]));
""",
        ),
        dict(
            name='Running count',
            idea='Count the current run of 1s, reset on 0, and remember the longest run.',
            approach=r"""
**One pass.** `run = x == 1 ? run + 1 : 0`; track the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class MaxConsecutiveOnes {
public:
    int findMaxConsecutiveOnes(const std::vector<int>& nums) {
        int run = 0, best = 0;
        for (int x : nums) {
            run = x == 1 ? run + 1 : 0;
            best = std::max(best, run);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let run = 0, best = 0;
  a.forEach((x, i) => { run = x ? run + 1 : 0; best = Math.max(best, run); A.step(x ? `1: the run grows to ${run}. Best ${best}.` : '0: the run resets.', A.arr('nums', a, { hl: { [i]: x ? 'ok' : 'bad' }, range: run ? [i - run + 1, i] : undefined }), A.vars({ run, best })); });
  A.step(`Longest run: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [1,1,0,1,1,1]', () => run([1, 1, 0, 1, 1, 1]));
""",
        ),
    ],
)
