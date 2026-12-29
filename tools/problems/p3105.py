"""3105. Longest Strictly Increasing or Strictly Decreasing Subarray"""

PROBLEM = dict(
    num=3105,
    slug='longest-strictly-increasing-or-strictly-decreasing-subarray',
    title='Longest Strictly Increasing or Strictly Decreasing Subarray',
    diff='Easy',
    topic='Array',
    spec=r"""
Return the length of the longest contiguous subarray that is strictly increasing or strictly decreasing.

**Example**
```
[1,4,3,3,2] → 2
[3,3,3,3]   → 1
[3,2,1]     → 3
```

**Constraints**
* `1 <= nums.length <= 50`
""",
    test=r"""
static LongestMonotonicSubarray solution;

TEST(examples) {
    expectEqual(2, solution.longestMonotonicSubarray({1, 4, 3, 3, 2}));
    expectEqual(1, solution.longestMonotonicSubarray({3, 3, 3, 3}));
    expectEqual(3, solution.longestMonotonicSubarray({3, 2, 1}));
    expectEqual(4, solution.longestMonotonicSubarray({5, 1, 2, 3, 9, 4}));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='For each start, run as far as possible in both directions of change.',
            approach=r"""
**Brute force.** From each index, count how long the values keep rising, and how long they keep falling.

* Time: **O(n²)** — a run per start.
* Space: **O(1)**
""",
            code=r"""
class LongestMonotonicSubarray {
public:
    int longestMonotonicSubarray(const std::vector<int>& nums) {
        int best = 1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int up = i + 1, down = i + 1;
            while (up < std::ssize(nums) && nums[up] > nums[up - 1]) ++up;
            while (down < std::ssize(nums) && nums[down] < nums[down - 1]) ++down;
            best = std::max(best, std::max(up, down) - i);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 1; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, i) => { let u = i + 1, d = i + 1; while (a[u] > a[u - 1]) u++; while (a[d] < a[d - 1]) d++; const e = Math.max(u, d); b = Math.max(b, e - i); A.step(`From ${i}: ${e - i === 1 ? 'length 1' : `${u > d ? 'rising' : 'falling'} for ${e - i} elements`}.`, A.arr('nums', a, { range: [i, e - 1] }), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rise in the middle', '[5,1,2,3,9,4]', () => run([5, 1, 2, 3, 9, 4]));
""",
        ),
        dict(
            name='Two run lengths',
            idea='Keep the length of the rising and of the falling run that end here.',
            approach=r"""
**Compare with the previous number.** If it is larger, the rising run grows and the falling one restarts at 1; if smaller, the other way round; if equal, both restart.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class LongestMonotonicSubarray {
public:
    int longestMonotonicSubarray(const std::vector<int>& nums) {
        int up = 1, down = 1, best = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            up = nums[i] > nums[i - 1] ? up + 1 : 1;
            down = nums[i] < nums[i - 1] ? down + 1 : 1;
            best = std::max(best, std::max(up, down));
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let u = 1, d = 1, b = 1; A.step('Both runs start with length 1.', A.arr('nums', a, { hl: { 0: 'cur' } }), A.vars({ rising: 1, falling: 1, best: 1 })); for (let i = 1; i < a.length; i++) { const c = a[i] - a[i - 1]; u = c > 0 ? u + 1 : 1; d = c < 0 ? d + 1 : 1; const l = Math.max(u, d); b = Math.max(b, l); A.step(`${a[i]} is ${c > 0 ? 'larger than' : c < 0 ? 'smaller than' : 'equal to'} ${a[i - 1]}: ${c > 0 ? `rising run of ${u}` : c < 0 ? `falling run of ${d}` : 'both runs restart'}.`, A.arr('nums', a, { range: [i - l + 1, i], hl: { [i]: 'cur' } }), A.vars({ rising: u, falling: d, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rise in the middle', '[5,1,2,3,9,4]', () => run([5, 1, 2, 3, 9, 4]));
A.scenario('Equal neighbours', '[1,4,3,3,2]', () => run([1, 4, 3, 3, 2]));
""",
        ),
    ],
)
