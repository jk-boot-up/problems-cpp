"""376. Wiggle Subsequence"""

PROBLEM = dict(
    num=376,
    slug='wiggle-subsequence',
    title='Wiggle Subsequence',
    diff='Medium',
    topic='Greedy',
    spec=r"""
A **wiggle sequence** has differences that strictly alternate between positive and negative (a single element, or two different
elements, also count). Return the length of the longest wiggle **subsequence** of `nums`.

**Example**
```
[1,7,4,9,2,5]               → 6
[1,17,5,10,13,15,10,5,16,8] → 7
[1,2,3,4,5,6,7,8,9]         → 2
```

**Constraints**
* `1 <= nums.length <= 1000`
""",
    test=r"""
static WiggleSubsequence solution;

TEST(examples) {
    expectEqual(6, solution.wiggleMaxLength({1, 7, 4, 9, 2, 5}));
    expectEqual(7, solution.wiggleMaxLength({1, 17, 5, 10, 13, 15, 10, 5, 16, 8}));
    expectEqual(2, solution.wiggleMaxLength({1, 2, 3, 4, 5, 6, 7, 8, 9}));
    expectEqual(1, solution.wiggleMaxLength({0, 0}));
    expectEqual(1, solution.wiggleMaxLength({5}));
    expectEqual(3, solution.wiggleMaxLength({3, 3, 3, 2, 5}));
}
""",
    versions=[
        dict(
            name='Best subsequence ending here',
            idea='Store for each number the longest one that ends with a rise and with a fall.',
            approach=r"""
**DP over pairs.** A rise to `nums[i]` continues a subsequence that ended with a fall at a smaller number, and the other way around. All numbers before are tested, although only the neighbour matters.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two lengths per number.
""",
            code=r"""
class WiggleSubsequence {
public:
    int wiggleMaxLength(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 1;
        std::vector<int> up(n);
        std::vector<int> down(n);
        for (int i = 0; i < n; ++i) {
            up[i] = down[i] = 1;
            for (int j = 0; j < i; ++j) {
                if (nums[j] < nums[i]) up[i] = std::max(up[i], down[j] + 1);
                if (nums[j] > nums[i]) down[i] = std::max(down[i], up[j] + 1);
            }
            best = std::max(best, std::max(up[i], down[i]));
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const U = [], D = []; A.step('Compute both lengths for each number.', A.arr('nums', a)); a.forEach((x, i) => { U[i] = D[i] = 1; let p = -1, q = -1; for (let j = 0; j < i; j++) { if (a[j] < x && D[j] + 1 > U[i]) { U[i] = D[j] + 1; p = j; } if (a[j] > x && U[j] + 1 > D[i]) { D[i] = U[j] + 1; q = j; } } A.step(`${x}: ${p < 0 ? 'no rise' : `rise from ${a[p]}, length ${U[i]}`}; ${q < 0 ? 'no fall' : `fall from ${a[q]}, length ${D[i]}`}.`, A.arr('nums', a, { hl: { ...(p < 0 ? {} : { [p]: 'ok' }), ...(q < 0 ? {} : { [q]: 'bad' }), [i]: 'cur' } }), A.arr('up', U, { hl: { [i]: 'ok' } }), A.arr('down', D, { hl: { [i]: 'ok' } })); }); const r = Math.max(...U, ...D); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Every number is used', '[1,7,4,9,2,5]', () => run([1, 7, 4, 9, 2, 5]));
A.scenario('Longer rises', '[1,17,5,10,13,15,10,5,16,8]', () => run([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]));
""",
        ),
        dict(
            name='Up/down greedy',
            idea='Track the longest wiggle ending with a rise and the longest ending with a fall.',
            approach=r"""
**Two counters.** `up` is the longest wiggle so far ending with a rise, `down` the longest ending with a fall. A rise extends a sequence
that last fell: `up = down + 1`; a fall sets `down = up + 1`; equal neighbours change nothing. This is the same as counting the turning
points of the sequence.

* Time: **O(n)** — one pass.
* Space: **O(1)**.
""",
            code=r"""
class WiggleSubsequence {
public:
    int wiggleMaxLength(const std::vector<int>& nums) {
        int up = 1, down = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return std::max(up, down);
    }
};
""",
            trace=r"""
function run(nums) {
  let up = 1, down = 1;
  A.step('up / down: the longest wiggle so far ending with a rise / with a fall. A single number counts as 1.', A.arr('nums', nums, { hl: { 0: 'cur' } }), A.vars({ up, down }));
  for (let i = 1; i < nums.length; i++) {
    let say;
    if (nums[i] > nums[i - 1]) { up = down + 1; say = `${nums[i - 1]} → ${nums[i]} rises: extend a sequence that fell. up = down + 1 = ${up}.`; }
    else if (nums[i] < nums[i - 1]) { down = up + 1; say = `${nums[i - 1]} → ${nums[i]} falls: extend a sequence that rose. down = up + 1 = ${down}.`; }
    else say = `${nums[i]} equals the previous value: nothing changes.`;
    A.step(say, A.arr('nums', nums, { hl: { [i - 1]: 'dim', [i]: 'cur' } }), A.vars({ up, down }));
  }
  A.step(`Longest wiggle: max(${up}, ${down}) = ${Math.max(up, down)}.`, A.text('Result', Math.max(up, down), 'ok'));
}
A.scenario('Full wiggle', '[1,7,4,9,2,5]', () => run([1, 7, 4, 9, 2, 5]));
A.scenario('Runs and ties', '[1,17,5,10,13,15,10,5,16,8]', () => run([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]));
""",
        ),
    ],
)
