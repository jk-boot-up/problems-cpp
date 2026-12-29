"""2104. Sum of Subarray Ranges"""

PROBLEM = dict(
    num=2104,
    slug='sum-of-subarray-ranges',
    title='Sum of Subarray Ranges',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
The range of a subarray is its largest minus its smallest element. Return the sum of the ranges of all subarrays.

**Example**
```
[1,2,3]        → 4
[1,3,3]        → 4
[4,-2,-3,4,1]  → 59
```

**Constraints**
* `1 <= nums.length <= 1000`
""",
    test=r"""
static SumOfSubarrayRanges solution;

TEST(examples) {
    expectEqual(4LL, solution.subArrayRanges({1, 2, 3}));
    expectEqual(4LL, solution.subArrayRanges({1, 3, 3}));
    expectEqual(59LL, solution.subArrayRanges({4, -2, -3, 4, 1}));
    expectEqual(0LL, solution.subArrayRanges({7}));
}
""",
    versions=[
        dict(
            name='Extend every subarray',
            idea='Keep the maximum and minimum while extending to the right.',
            approach=r"""
**Two loops.** For each start, the maximum and minimum are updated with every new element. Fast enough for 1000 elements.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**
""",
            code=r"""
class SumOfSubarrayRanges {
public:
    long long subArrayRanges(const std::vector<int>& nums) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int min = nums[i], max = nums[i];
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                min = std::min(min, nums[j]);
                max = std::max(max, nums[j]);
                sum += static_cast<long long>(max) - min;
            }
        }
        return sum;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let s = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((x, i) => { let m = x, M = x; const R = a.map(() => ''); for (let j = i; j < a.length; j++) { m = Math.min(m, a[j]); M = Math.max(M, a[j]); R[j] = M - m; s += M - m; } A.step(`From index ${i}: the ranges are ${R.slice(i).join(', ')}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('range up to here', R), A.vars({ sum: s })); }); A.step(`Sum ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Negative numbers', '[4,-2,-3,4,1]', () => run([4, -2, -3, 4, 1]));
""",
        ),
        dict(
            name='Contribution as maximum and minimum',
            idea='Count for each element in how many subarrays it is the maximum and in how many the minimum.',
            approach=r"""
**Sum of maxima minus sum of minima.** A stack with falling values finds for every element the next larger one on both sides. If an element at `i` is the maximum between the borders `l` and `r`, this holds for `(i - l) · (r - i)` subarrays. For equal values, one side is strict and the other is not, so that nothing is counted twice. For the minima, run the same with negated values.

* Time: **O(n)** — each index is pushed and popped once per run.
* Space: **O(n)** — the stack.
""",
            code=r"""
class SumOfSubarrayRanges {
public:
    long long subArrayRanges(const std::vector<int>& nums) { return sumOfMaxima(nums, 1) + sumOfMaxima(nums, -1); }

private:
    long long sumOfMaxima(const std::vector<int>& nums, int sign) {
        long long sum = 0;
        std::stack<int> stack;
        for (int r = 0; r <= std::ssize(nums); ++r) {
            while (!stack.empty() && (r == std::ssize(nums) || static_cast<long long>(sign) * nums[r] >
                                                                   static_cast<long long>(sign) * nums[stack.top()])) {
                int i = stack.top();
                stack.pop();
                int l = stack.empty() ? -1 : stack.top();
                sum += static_cast<long long>(sign) * nums[i] * (i - l) * (r - i);
            }
            stack.push(r);
        }
        return sum;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length; A.step('Add up all maxima, then subtract all minima.', A.arr('nums', a)); const f = g => { let s = 0; const k = [], W = g > 0 ? 'maximum' : 'minimum'; for (let r = 0; r <= n; r++) { while (k.length && (r === n || g * a[r] > g * a[k.at(-1)])) { const i = k.pop(), l = k.length ? k.at(-1) : -1, c = (i - l) * (r - i); s += a[i] * c; A.step(`${a[i]} is the ${W} from ${l + 1} to ${r - 1}: ${i - l} × ${r - i} = ${c} subarray${c > 1 ? 's' : ''}, add ${a[i] * c}.`, A.arr('nums', a, { range: [l + 1, r - 1], hl: { [i]: g > 0 ? 'ok' : 'alt' } }), A.stack('stack', k.map(j => a[j])), A.vars({ [`sum of ${g > 0 ? 'maxima' : 'minima'}`]: s })); } k.push(r); } return s; }; const x = f(1), y = f(-1); A.step(`${x} − ${y < 0 ? `(${y})` : y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('Negative numbers', '[4,-2,-3,4,1]', () => run([4, -2, -3, 4, 1]));
A.scenario('Equal values', '[1,3,3]', () => run([1, 3, 3]));
""",
        ),
    ],
)
