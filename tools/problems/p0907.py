"""907. Sum of Subarray Minimums"""

PROBLEM = dict(
    num=907,
    slug='sum-of-subarray-minimums',
    title='Sum of Subarray Minimums',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Return the sum of `min(b)` over every contiguous subarray `b` of `arr`, modulo `10^9 + 7`.

**Example**
```
[3,1,2,4]        → 17   (3+1+2+4 + 1+1+2 + 1+1 + 1)
[11,81,94,43,3]  → 444
```

**Constraints**
* `1 <= arr.length, arr[i] <= 3 * 10^4`
""",
    test=r"""
static SumSubarrayMins solution;

TEST(examples) {
    expectEqual(17, solution.sumSubarrayMins({3, 1, 2, 4}));
    expectEqual(444, solution.sumSubarrayMins({11, 81, 94, 43, 3}));
    expectEqual(12, solution.sumSubarrayMins({2, 2, 2}));
    expectEqual(5, solution.sumSubarrayMins({5}));
}
""",
    versions=[
        dict(
            name='Running minimum from every start',
            idea='Extend each start to the right, keeping the minimum so far and adding it each time.',
            approach=r"""
**Brute force.** For a fixed start, the minimum of the subarray ending at `j` is the smaller of the previous minimum and `arr[j]`.

* Time: **O(n²)** — every subarray once.
* Space: **O(1)**
""",
            code=r"""
class SumSubarrayMins {
public:
    int sumSubarrayMins(const std::vector<int>& arr) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int min = arr[i];
            for (int j = i; j < std::ssize(arr); ++j) {
                min = std::min(min, arr[j]);
                sum += min;
            }
        }
        return static_cast<int>(sum % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let sum = 0; A.step('Extend every start to the right and track the minimum.', A.arr('arr', a));
  for (let i = 0; i < a.length; i++) { let m = a[i]; for (let j = i; j < a.length; j++) { m = Math.min(m, a[j]); sum += m; A.step(`Subarray ${i}..${j}: minimum ${m}.`, A.arr('arr', a, { range: [i, j], hl: { [j]: 'cur' } }), A.vars({ min: m, sum })); } }
  A.step(`Sum: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('LeetCode example', '[3,1,2,4]', () => run([3, 1, 2, 4]));
""",
        ),
        dict(
            name='Monotonic stack of contributions',
            idea='Ask how many subarrays each element is the minimum of, instead of finding the minimum of each subarray.',
            approach=r"""
**Contribution of each element.** `arr[i]` is the minimum of all subarrays that stay between the previous smaller element at `l` and the next smaller-or-equal element at
`r`: `(i - l) * (r - i)` of them. A stack of rising values finds both borders: when an element is popped, the new element is its right border and
the one below it on the stack is its left border. Treating equal values as smaller on only one side avoids double counting.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class SumSubarrayMins {
public:
    int sumSubarrayMins(const std::vector<int>& arr) {
        int n = std::ssize(arr), top = -1;
        std::vector<int> stack(n);
        long long sum = 0;
        for (int r = 0; r <= n; ++r) {
            while (top >= 0 && (r == n || arr[stack[top]] >= arr[r])) {
                int i = stack[top--], l = top >= 0 ? stack[top] : -1;
                sum += static_cast<long long>(arr[i]) * (i - l) * (r - i);
            }
            if (r < n) stack[++top] = r;
        }
        return static_cast<int>(sum % 1'000'000'007);
    }
};
""",
            trace=r"""
function run(a) {
  const st = []; let sum = 0; A.step('Keep a stack of rising values. Popping a value reveals both of its borders.', A.arr('arr', a), A.stack('stack (values)', []));
  for (let r = 0; r <= a.length; r++) { while (st.length && (r === a.length || a[st.at(-1)] >= a[r])) { const i = st.pop(), l = st.length ? st.at(-1) : -1, c = (i - l) * (r - i); sum += a[i] * c; A.step(`${a[i]} is the minimum of ${i - l} × ${r - i} = ${c} subarrays: add ${a[i] * c}.`, A.arr('arr', a, { range: [l + 1, r - 1], hl: { [i]: 'ok', ...(r < a.length ? { [r]: 'bad' } : {}) } }), A.stack('stack (values)', st.map(x => a[x])), A.vars({ sum })); } if (r < a.length) { st.push(r); A.step(`Push ${a[r]}.`, A.arr('arr', a, { hl: { [r]: 'cur' } }), A.stack('stack (values)', st.map(x => a[x])), A.vars({ sum })); } }
  A.step(`The sum of all minimums is ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('LeetCode example', '[3,1,2,4]', () => run([3, 1, 2, 4]));
A.scenario('Equal values', '[2,2,2]', () => run([2, 2, 2]));
""",
        ),
    ],
)
