"""456. 132 Pattern"""

PROBLEM = dict(
    num=456,
    slug='132-pattern',
    title='132 Pattern',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Return `true` if there are indices `i < j < k` with `nums[i] < nums[k] < nums[j]` (a "132" shape).

**Example**
```
[1,2,3,4]  → false
[3,1,4,2]  → true    (1, 4, 2)
[-1,3,2,0] → true
```

**Constraints**
* `1 <= nums.length <= 2 * 10^5`
""",
    test=r"""
static Pattern132 solution;

TEST(examples) {
    expectFalse(solution.find132pattern({1, 2, 3, 4}));
    expectTrue(solution.find132pattern({3, 1, 4, 2}));
    expectTrue(solution.find132pattern({-1, 3, 2, 0}));
    expectFalse(solution.find132pattern({1, 0, 1, -4, -3}));
    expectTrue(solution.find132pattern({3, 5, 0, 3, 4}));
    expectFalse(solution.find132pattern({1}));
    expectFalse(solution.find132pattern({INT_MIN, INT_MIN}));
}
""",
    versions=[
        dict(
            name='Prefix minimum, check every pair',
            idea="For each j, the best '1' is the minimum to its left; look for a k with that minimum < nums[k] < nums[j].",
            approach=r"""
**Fix the middle.** Track the smallest value before `j`. For each later `k`, check `min < nums[k] < nums[j]`.

* Time: **O(n²)** — for each middle number, all numbers behind it are checked.
* Space: **O(1)**.
""",
            code=r"""
class Pattern132 {
public:
    bool find132pattern(const std::vector<int>& nums) {
        int min = INT_MAX;
        for (int j = 0; j < std::ssize(nums); ++j) {
            min = std::min(min, nums[j]);
            for (int k = j + 1; k < std::ssize(nums); ++k)
                if (min < nums[k] && nums[k] < nums[j]) return true;
        }
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(nums) {
  let min = Infinity;
  A.step('For each middle j, use the smallest value seen so far as the "1".', A.arr('nums', nums));
  for (let j = 0; j < nums.length; j++) {
    min = Math.min(min, nums[j]);
    for (let k = j + 1; k < nums.length; k++) {
      const ok = min < nums[k] && nums[k] < nums[j];
      A.step(`j = ${j} (${nums[j]}), min ${min}, k = ${k} (${nums[k]}): ${ok ? 'fits between. Found.' : 'does not fit.'}`, A.arr('nums', nums, { hl: { [j]: 'cur', [k]: ok ? 'ok' : 'bad' } }));
      if (ok) { A.step('A 132 pattern exists.', A.text('Result', 'true', 'ok')); return; }
    }
  }
  A.step('No pattern.', A.text('Result', 'false', 'bad'));
}
A.scenario('Found', '[3,1,4,2]', () => run([3, 1, 4, 2]));
""",
        ),
        dict(
            name='Monotonic stack from the right',
            idea="Scan from the right with a decreasing stack; values popped become the best '2', and any smaller element is the '1'.",
            approach=r"""
**Right to left.** Keep a stack of candidates for the "3", decreasing from bottom to top, and `third`, the largest value that has been
popped (a valid "2": something bigger sits to its left). When a new value is bigger than the top, pop: each popped value has a bigger
"3" left of it, so it can serve as "2". If a value is smaller than `third`, it is the "1".

* Time: **O(n)** — each value is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class Pattern132 {
public:
    bool find132pattern(const std::vector<int>& nums) {
        std::stack<int> stack;
        long long third = LLONG_MIN;
        for (int i = std::ssize(nums) - 1; i >= 0; --i) {
            if (nums[i] < third) return true;
            while (!stack.empty() && stack.top() < nums[i]) {
                third = stack.top();
                stack.pop();
            }
            stack.push(nums[i]);
        }
        return false;
    }
};
""",
            trace=r"""
function run(nums) {
  const st = []; let third = -Infinity;
  A.step('Scan from the right. The stack holds "3" candidates; third is the best "2" found so far (it has a bigger value to its left).', A.arr('nums', nums), A.stack('stack', st), A.vars({ third: '−∞' }));
  for (let i = nums.length - 1; i >= 0; i--) {
    const v = nums[i];
    if (v < third) { A.step(`${v} < third (${third}): ${v} is the "1". Found a 132 pattern.`, A.arr('nums', nums, { hl: { [i]: 'ok' } }), A.vars({ third }), A.text('Result', 'true', 'ok')); return; }
    const popped = [];
    while (st.length && st[st.length - 1] < v) { third = st.pop(); popped.push(third); }
    st.push(v);
    A.step(popped.length ? `${v} is bigger than ${popped.join(', ')}: they can be "2" with ${v} as "3". third = ${third}.` : `Push ${v}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.stack('stack', st), A.vars({ third: third === -Infinity ? '−∞' : third }));
  }
  A.step('No value was smaller than a valid "2".', A.text('Result', 'false', 'bad'));
}
A.scenario('Found', '[3,1,4,2]', () => run([3, 1, 4, 2]));
A.scenario('Increasing', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
