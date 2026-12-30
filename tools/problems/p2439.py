"""2439. Minimize Maximum of Array"""

PROBLEM = dict(
    num=2439,
    slug='minimize-maximum-of-array',
    title='Minimize Maximum of Array',
    diff='Medium',
    topic='Greedy',
    spec=r"""
One operation chooses an index `i > 0` with `nums[i] > 0`, decreases `nums[i]` by 1 and increases `nums[i-1]` by 1. Return the smallest possible maximum after any number of operations.

**Example**
```
[3,7,1,6] → 5
[10,1]    → 10
```

**Constraints**
* up to `10^5` numbers up to `10^9`
""",
    test=r"""
static MinimizeMaximum solution;

TEST(examples) {
    expectEqual(5, solution.minimizeArrayValue({3, 7, 1, 6}));
    expectEqual(10, solution.minimizeArrayValue({10, 1}));
    expectEqual(1000000000, solution.minimizeArrayValue({1000000000, 1000000000, 1000000000}));
    expectEqual(3, solution.minimizeArrayValue({0, 0, 8}));
}
""",
    versions=[
        dict(
            name='Binary search over the maximum',
            idea='Test a limit by pushing everything above it to the left.',
            approach=r"""
**Test from the right.** For a limit, go from right to left and carry the excess to the left neighbour. The limit is possible if the first number stays within it.

* Time: **O(n log V)** — `V` is the largest number; one pass per test.
* Space: **O(1)**
""",
            code=r"""
class MinimizeMaximum {
public:
    int minimizeArrayValue(const std::vector<int>& nums) {
        int lo = 0, hi = 0;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (possible(nums, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool possible(const std::vector<int>& nums, int limit) {
        long long excess = 0;
        for (int i = std::ssize(nums) - 1; i > 0; --i) excess = std::max<long long>(0, excess + nums[i] - limit);
        return excess + nums[0] <= limit;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  let l = 0, h = Math.max(...a); A.step(`The answer is between 0 and ${h}.`, A.arr('nums', a), A.vars({ lo: l, hi: h })); while (l < h) { const m = (l + h) >> 1, B = a.slice(); for (let i = a.length - 1; i > 0; i--) if (B[i] > m) { B[i - 1] += B[i] - m; B[i] = m; } const o = B[0] <= m; if (o) h = m; else l = m + 1; A.step(`Limit ${m}: push the excess to the left. ${B[0]} at the front is ${o ? 'fine' : 'too much'}.`, A.arr('after pushing', B, { hl: { 0: o ? 'ok' : 'bad' } }), A.vars({ lo: l, hi: h })); } A.step('Only one value is left.', A.vars({ lo: l, hi: h })); A.step(`The maximum is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Large number in the middle', '[3,7,1,6]', () => run([3, 7, 1, 6]));
""",
        ),
        dict(
            name='Average of each prefix',
            idea='Values can only move to the left, so each prefix keeps at least its own sum.',
            approach=r"""
**Lower limit that is reached.** The sum of the first `i + 1` numbers can never become smaller, so the maximum is at least their average, rounded up. The largest of these averages is also sufficient, because everything above it can be pushed to the left.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinimizeMaximum {
public:
    int minimizeArrayValue(const std::vector<int>& nums) {
        long long sum = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            best = std::max(best, (sum + i) / (i + 1));
        }
        return static_cast<int>(best);
    }
};
""",
            trace=r"""
function run(a) {
  let s = 0, b = 0; A.step('Each prefix keeps at least its sum.', A.arr('nums', a)); a.forEach((x, i) => { s += x; const v = Math.ceil(s / (i + 1)), n = v > b; b = Math.max(b, v); A.step(`Sum ${s} on ${i + 1} place${i ? 's' : ''}: at least ${v}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: n ? 'ok' : 'cur' } }), A.vars({ sum: s, average: v, best: b })); }); A.step(`The maximum is ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Large number in the middle', '[3,7,1,6]', () => run([3, 7, 1, 6]));
A.scenario('Large number at the end', '[2,0,1,0,12]', () => run([2, 0, 1, 0, 12]));
""",
        ),
    ],
)
