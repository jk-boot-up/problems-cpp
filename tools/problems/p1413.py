"""1413. Minimum Value to Get Positive Step by Step Sum"""

PROBLEM = dict(
    num=1413,
    slug='minimum-value-to-get-positive-step-by-step-sum',
    title='Minimum Value to Get Positive Step by Step Sum',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
Starting from a positive `startValue`, add the numbers of `nums` one after another. Return the smallest start value for which the sum is never below 1.

**Example**
```
[-3,2,-3,4,2] → 5
[1,2]         → 1
[1,-2,-3]     → 5
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static MinimumStartValue solution;

TEST(examples) {
    expectEqual(5, solution.minStartValue({-3, 2, -3, 4, 2}));
    expectEqual(1, solution.minStartValue({1, 2}));
    expectEqual(5, solution.minStartValue({1, -2, -3}));
}
""",
    versions=[
        dict(
            name='Try start values',
            idea='Test 1, 2, 3 … until the sum stays positive.',
            approach=r"""
**Trial.** For each start value, walk through the numbers and stop if the sum falls below 1.

* Time: **O(n · V)** — `V` is the answer.
* Space: **O(1)**
""",
            code=r"""
class MinimumStartValue {
public:
    int minStartValue(const std::vector<int>& nums) {
        for (int start = 1;; ++start) {
            int sum = start;
            bool ok = true;
            for (int x : nums) {
                sum += x;
                ok &= sum >= 1;
            }
            if (ok) return start;
        }
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Try start values from 1 upwards.', A.arr('nums', a)); for (let v = 1; ; v++) { const p = []; let s = v; for (const x of a) { s += x; p.push(s); if (s < 1) break; } const ok = p.length === a.length && s >= 1; A.step(ok ? `Start ${v}: never below 1.` : `Start ${v}: falls to ${s} after ${p.length} number${p.length > 1 ? 's' : ''}.`, A.arr('nums', a), A.arr('sum', p, { hl: { [p.length - 1]: ok ? 'ok' : 'bad' } })); if (ok) { A.step(`Smallest start value: ${v}.`, A.text('Result', v, 'ok')); return; } }
}
A.scenario('Falling', '[1,-2,-3]', () => run([1, -2, -3]));
""",
        ),
        dict(
            name='Lowest prefix sum',
            idea='The start value only has to lift the lowest running sum up to 1.',
            approach=r"""
**The deepest point decides.** Compute the running sum from 0 and its minimum `low` (including the 0 at the start). The start value must satisfy `start + low >= 1`, so it is `1 - low`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinimumStartValue {
public:
    int minStartValue(const std::vector<int>& nums) {
        int sum = 0, low = 0;
        for (int x : nums) {
            sum += x;
            low = std::min(low, sum);
        }
        return 1 - low;
    }
};
""",
            trace=r"""
function run(a) {
  let s = 0, l = 0; const P = []; A.step('Track the running sum and its lowest value.', A.arr('nums', a)); a.forEach((x, i) => { s += x; const w = s < l; l = Math.min(l, s); P.push(s); A.step(`Running sum ${s}${w ? ': a new low' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('running sum', P, { hl: { [i]: w ? 'bad' : 'ok' } }), A.vars({ lowest: l })); }); A.step(`Start with 1 − (${l}) = ${1 - l}.`, A.arr('sums with this start', P.map(x => x + 1 - l)), A.text('Result', 1 - l, 'ok'));
}
A.scenario('Goes below zero twice', '[-3,2,-3,4,2]', () => run([-3, 2, -3, 4, 2]));
A.scenario('Falling', '[1,-2,-3]', () => run([1, -2, -3]));
""",
        ),
    ],
)
