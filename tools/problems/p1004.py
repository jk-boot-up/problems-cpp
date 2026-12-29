"""1004. Max Consecutive Ones III"""

PROBLEM = dict(
    num=1004,
    slug='max-consecutive-ones-iii',
    title='Max Consecutive Ones III',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Given a binary array and an integer `k`, return the longest run of `1`s you can get by flipping at most `k` zeros.

**Example**
```
nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2 → 6
nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3 → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`; `0 <= k <= nums.length`
""",
    test=r"""
static MaxConsecutiveOnesIII solution;

TEST(examples) {
    expectEqual(6, solution.longestOnes({1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0}, 2));
    expectEqual(10, solution.longestOnes({0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1}, 3));
    expectEqual(0, solution.longestOnes({0, 0}, 0));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Go right until more than k zeros have been seen.',
            approach=r"""
**Brute force.** Every start counts its zeros again.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**
""",
            code=r"""
class MaxConsecutiveOnesIII {
public:
    int longestOnes(const std::vector<int>& nums, int k) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int zeros = 0, end = start;
            while (end < std::ssize(nums) && zeros + 1 - nums[end] <= k) zeros += 1 - nums[end++];
            best = std::max(best, end - start);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = 0; A.step(`At most ${k} zeros may be flipped.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let z = 0, e = i; while (e < a.length && z + 1 - a[e] <= k) z += 1 - a[e++]; const n = e - i > b; b = Math.max(b, e - i); A.step(`Start ${i}: length ${e - i}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, Math.max(i, e - 1)], hl: { ...Object.fromEntries(a.flatMap((x, j) => (j >= i && j < e && !x ? [[j, 'alt']] : []))), [e]: 'bad' } }), A.vars({ zeros: z, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two flips', 'k = 2', () => run([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2));
A.scenario('No flips', 'k = 0', () => run([1, 0, 1, 1, 0], 0));
""",
        ),
        dict(
            name='Sliding window with a zero budget',
            idea='Keep a window with at most k zeros (the zeros you would flip); shrink from the left when it has too many.',
            approach=r"""
**Window with ≤ k zeros.** Extend the right edge; count zeros inside. While the count exceeds `k`, move the left edge past a zero. The window
length is a candidate answer.

* Time: **O(n)** — each index enters and leaves once.
* Space: **O(1)** — a counter.
""",
            code=r"""
class MaxConsecutiveOnesIII {
public:
    int longestOnes(const std::vector<int>& nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (nums[right] == 0) ++zeros;
            while (zeros > k) {
                if (nums[left++] == 0) --zeros;
            }
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  let left = 0, zeros = 0, best = 0;
  A.step(`The window may hold at most ${k} zeros: those are the ones we would flip.`, A.arr('nums', a), A.vars({ zeros, best }));
  for (let r = 0; r < a.length; r++) {
    if (!a[r]) zeros++;
    let shrank = false;
    while (zeros > k) { if (!a[left++]) zeros--; shrank = true; }
    best = Math.max(best, r - left + 1);
    A.step(`Add ${a[r]}.${shrank ? ` Too many zeros: move the left edge to ${left}.` : ''} Window length ${r - left + 1}, best ${best}.`, A.arr('nums', a, { range: [left, r], hl: Object.fromEntries(a.map((v, i) => [i, i >= left && i <= r && !v ? 'alt' : ''])) }), A.vars({ zeros, best }));
  }
  A.step(`Longest run after flipping: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('k = 2', 'nums = [1,1,1,0,0,0,1,1,1,1,0]', () => run([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2));
""",
        ),
    ],
)
