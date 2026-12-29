"""896. Monotonic Array"""

PROBLEM = dict(
    num=896,
    slug='monotonic-array',
    title='Monotonic Array',
    diff='Easy',
    topic='Array',
    spec=r"""
Return whether `nums` never falls or never rises.

**Example**
```
[1,2,2,3] → true
[6,5,4,4] → true
[1,3,2]   → false
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MonotonicArray solution;

TEST(examples) {
    expectTrue(solution.isMonotonic({1, 2, 2, 3}));
    expectTrue(solution.isMonotonic({6, 5, 4, 4}));
    expectFalse(solution.isMonotonic({1, 3, 2}));
    expectTrue(solution.isMonotonic({4}));
}
""",
    versions=[
        dict(
            name='Compare with the overall direction',
            idea='First and last element tell the only possible direction; check it in one pass.',
            approach=r"""
**Direction first.** If the last element is at least as large as the first, the array can only be rising, otherwise only falling. Stop at the first pair that contradicts it.

* Time: **O(n)** — one pass, with an early exit.
* Space: **O(1)**
""",
            code=r"""
class MonotonicArray {
public:
    bool isMonotonic(const std::vector<int>& nums) {
        int direction = (nums.back() > nums[0]) - (nums.back() < nums[0]);
        for (int i = 1; i < std::ssize(nums); ++i) {
            int step = (nums[i] > nums[i - 1]) - (nums[i] < nums[i - 1]);
            if (step != 0 && step != direction) return false;
        }
        return true;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const d = Math.sign(a.at(-1) - a[0]), N = { 1: 'rising', 0: 'constant', '-1': 'falling' }; A.step(`From ${a[0]} to ${a.at(-1)}: it can only be ${N[d]}.`, A.arr('nums', a, { hl: { 0: 'cur', [a.length - 1]: 'cur' } })); for (let i = 1; i < a.length; i++) { const s = Math.sign(a[i] - a[i - 1]), b = s && s !== d; A.step(`${a[i - 1]} to ${a[i]}: ${b ? 'the wrong direction' : 'fine'}.`, A.arr('nums', a, { hl: { [i - 1]: b ? 'bad' : 'ok', [i]: b ? 'bad' : 'ok' } })); if (b) { A.step('Not monotonic.', A.text('Result', false, 'bad')); return; } } A.step('Monotonic.', A.text('Result', true, 'ok'));
}
A.scenario('Never rises', '[6,5,4,4]', () => run([6, 5, 4, 4]));
A.scenario('Both directions', '[1,3,2,4]', () => run([1, 3, 2, 4]));
""",
        ),
        dict(
            name='Rule out both directions',
            idea='Remember whether the array ever rises and ever falls; both together are not allowed.',
            approach=r"""
**Two flags.** Compare neighbours. One rise excludes a falling array, one fall a rising one. Equal neighbours change nothing.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MonotonicArray {
public:
    bool isMonotonic(const std::vector<int>& nums) {
        bool rises = false, falls = false;
        for (int i = 1; i < std::ssize(nums); ++i) {
            rises |= nums[i] > nums[i - 1];
            falls |= nums[i] < nums[i - 1];
        }
        return !(rises && falls);
    }
};
""",
            trace=r"""
function run(a) {
  let r = false, f = false; A.step('Compare all neighbours.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { r ||= a[i] > a[i - 1]; f ||= a[i] < a[i - 1]; A.step(`${a[i - 1]} to ${a[i]}: ${a[i] > a[i - 1] ? 'rises' : a[i] < a[i - 1] ? 'falls' : 'equal'}.`, A.arr('nums', a, { hl: { [i - 1]: 'cur', [i]: r && f ? 'bad' : 'ok' } }), A.vars({ rises: r, falls: f })); } const o = !(r && f); A.step(o ? 'Not both directions: monotonic.' : 'It rises and falls: not monotonic.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Never falls', '[1,2,2,3]', () => run([1, 2, 2, 3]));
A.scenario('Both directions', '[1,3,2,4]', () => run([1, 3, 2, 4]));
""",
        ),
    ],
)
