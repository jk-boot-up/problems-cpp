"""334. Increasing Triplet Subsequence"""

PROBLEM = dict(
    num=334,
    slug='increasing-triplet-subsequence',
    title='Increasing Triplet Subsequence',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Return `true` if there are indices `i < j < k` with `nums[i] < nums[j] < nums[k]`.

**Example**
```
[1,2,3,4,5] → true,   [5,4,3,2,1] → false,   [2,1,5,0,4,6] → true
```

**Constraints**
* `1 <= nums.length <= 5 * 10^5`

**Follow-up:** O(n) time, O(1) space.
""",
    test=r"""
static IncreasingTriplet solution;

TEST(examples) {
    expectTrue(solution.increasingTriplet({1, 2, 3, 4, 5}));
    expectFalse(solution.increasingTriplet({5, 4, 3, 2, 1}));
    expectTrue(solution.increasingTriplet({2, 1, 5, 0, 4, 6}));
}
""",
    versions=[
        dict(
            name='Smaller before and larger behind',
            idea='Test each number as the middle of the triplet.',
            approach=r"""
**Two helper arrays.** The middle number needs a smaller one before it and a larger one behind it. The smallest number on the left and the largest one on the right are enough to decide.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class IncreasingTriplet {
public:
    bool increasingTriplet(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> least = nums;
        std::vector<int> greatest = nums;
        for (int i = 1; i < n; ++i) least[i] = std::min(least[i - 1], nums[i]);
        for (int i = n - 2; i >= 0; --i) greatest[i] = std::max(greatest[i + 1], nums[i]);
        for (int i = 0; i < n; ++i)
            if (least[i] < nums[i] && nums[i] < greatest[i]) return true;
        return false;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, L = a.map((_, i) => Math.min(...a.slice(0, i + 1))), G = a.map((_, i) => Math.max(...a.slice(i))); A.step('Search a middle number.', A.arr('nums', a)); A.step('The smallest number up to each place.', A.arr('nums', a), A.arr('least', L)); A.step('The largest number from each place on.', A.arr('nums', a), A.arr('least', L), A.arr('greatest', G)); for (let i = 0; i < n; i++) { const p = L[i] < a[i], q = a[i] < G[i]; A.step(p && q ? `${L[i]} < ${a[i]} < ${G[i]}: a triplet.` : `${a[i]}: ${!p ? 'nothing smaller before it' : 'nothing larger behind it'}.`, A.arr('nums', a, { hl: { [i]: p && q ? 'ok' : 'cur' } }), A.arr('least', L, { hl: { [i]: p ? 'ok' : 'bad' } }), A.arr('greatest', G, { hl: { [i]: q ? 'ok' : 'bad' } })); if (p && q) { A.step('Found.', A.text('Result', true, 'ok')); return; } } A.step('No number fits.', A.text('Result', false, 'bad'));
}
A.scenario('Numbers far apart', '[2,1,5,0,4,6]', () => run([2, 1, 5, 0, 4, 6]));
A.scenario('Decreasing', '[5,4,3,2,1]', () => run([5, 4, 3, 2, 1]));
""",
        ),
        dict(
            name='Two smallest tails',
            idea='Keep the smallest possible first and second values; any number above both completes a triplet.',
            approach=r"""
**Greedy tails.** `first` is the smallest value seen; `second` the smallest value that has a smaller value before it. A number larger than
`second` closes a triplet. Lowering `first` later is safe: `second` still has some smaller value before it.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two numbers.
""",
            code=r"""
class IncreasingTriplet {
public:
    bool increasingTriplet(const std::vector<int>& nums) {
        int first = INT_MAX, second = INT_MAX;
        for (int x : nums) {
            if (x <= first) first = x;
            else if (x <= second) second = x;
            else return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a) {
  let f = Infinity, s = Infinity; const fm = x => (x === Infinity ? '∞' : x);
  A.step('first: smallest value so far. second: smallest value that has something smaller before it.', A.arr('nums', a), A.vars({ first: '∞', second: '∞' }));
  for (let i = 0; i < a.length; i++) {
    const x = a[i];
    if (x <= f) { f = x; A.step(`${x} is a new smallest first value.`, A.arr('nums', a, { hl: { [i]: 'sel' } }), A.vars({ first: fm(f), second: fm(s) })); }
    else if (x <= s) { s = x; A.step(`${x} is larger than first but a better (smaller) second value.`, A.arr('nums', a, { hl: { [i]: 'alt' } }), A.vars({ first: fm(f), second: fm(s) })); }
    else { A.step(`${x} is larger than second (${s}), which is larger than a value before it: a triplet exists.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
  }
  A.step('No triplet.', A.text('Result', 'false', 'bad'));
}
A.scenario('Tricky order', 'nums = [2,1,5,0,4,6]', () => run([2, 1, 5, 0, 4, 6]));
""",
        ),
    ],
)
