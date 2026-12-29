"""503. Next Greater Element II"""

PROBLEM = dict(
    num=503,
    slug='next-greater-element-ii',
    title='Next Greater Element II',
    diff='Medium',
    topic='Stack',
    spec=r"""
`nums` is **circular**. For each element, return the first greater value found by moving right (wrapping around), or `-1`.

**Example**
```
[1,2,1] → [2,-1,2],   [1,2,3,4,3] → [2,3,4,-1,4]
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static NextGreaterElementII solution;

TEST(examples) {
    expectEqual({2, -1, 2}, solution.nextGreaterElements({1, 2, 1}));
    expectEqual({2, 3, 4, -1, 4}, solution.nextGreaterElements({1, 2, 3, 4, 3}));
}
""",
    versions=[
        dict(
            name='Walk around for each number',
            idea='Go right from every index, around the end, until a larger number appears.',
            approach=r"""
**Brute force.** The remainder `% n` continues at the front after the last index. After `n - 1` steps, every other number was seen.

* Time: **O(n²)** — up to `n` steps per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class NextGreaterElementII {
public:
    std::vector<int> nextGreaterElements(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            out[i] = -1;
            for (int step = 1; step < n; ++step) {
                int next = nums[(i + step) % n];
                if (next > nums[i]) {
                    out[i] = next;
                    break;
                }
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const n = a.length, R = a.map(() => ''); A.step('After the last number, the first one follows.', A.arr('nums', a)); a.forEach((x, i) => { let s = 1; const H = {}; while (s < n && a[(i + s) % n] <= x) { H[(i + s) % n] = 'sel'; s++; } const f = s < n, j = (i + s) % n; R[i] = f ? a[j] : -1; if (f) H[j] = 'ok'; A.step(f ? `${x} at ${i}: ${a[j]} at ${j} is larger${j < i ? ', found after the turn' : ''}.` : `${x} at ${i}: no number is larger.`, A.arr('nums', a, { hl: { ...H, [i]: 'cur' } }), A.arr('next greater', R, { hl: { [i]: f ? 'ok' : 'bad' } })); }); A.step('All numbers.', A.arr('Result', R));
}
A.scenario('Around the end', '[1,2,3,4,3]', () => run([1, 2, 3, 4, 3]));
A.scenario('Falling numbers', '[5,3,2]', () => run([5, 3, 2]));
""",
        ),
        dict(
            name='Monotonic stack over two passes',
            idea='Scan the circular array twice with a stack of indices; the second pass resolves elements that wrap around.',
            approach=r"""
**Virtual doubled array.** Iterate `i` from 0 to `2n - 1` using `nums[i % n]`; pop smaller indices from the stack and set their answer.
Only push indices during the first pass.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class NextGreaterElementII {
public:
    std::vector<int> nextGreaterElements(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n, -1);
        std::stack<int> stack;
        for (int i = 0; i < 2 * n; ++i) {
            int x = nums[i % n];
            while (!stack.empty() && nums[stack.top()] < x) {
                out[stack.top()] = x;
                stack.pop();
            }
            if (i < n) stack.push(i);
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, out = new Array(n).fill(-1), st = [];
  for (let i = 0; i < 2 * n; i++) {
    const x = a[i % n], res = [];
    while (st.length && a[st[st.length - 1]] < x) { const j = st.pop(); out[j] = x; res.push(j); }
    if (i < n) st.push(i);
    A.step(`${i < n ? 'First' : 'Second (wrap-around)'} pass, value ${x}: ${res.length ? `answers index${res.length > 1 ? 'es' : ''} ${res.join(', ')}` : 'resolves nothing'}.`, A.arr('nums', a, { hl: { [i % n]: 'cur', ...Object.fromEntries(res.map(j => [j, 'ok'])) } }), A.stack('waiting indices', st), A.arr('answer', out));
  }
}
A.scenario('Circular', 'nums = [1,2,3,4,3]', () => run([1, 2, 3, 4, 3]));
""",
        ),
    ],
)
