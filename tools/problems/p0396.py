"""396. Rotate Function"""

PROBLEM = dict(
    num=396,
    slug='rotate-function',
    title='Rotate Function',
    diff='Medium',
    topic='Math',
    spec=r"""
Let `arr_k` be `nums` rotated by `k` positions clockwise, and `F(k) = 0 * arr_k[0] + 1 * arr_k[1] + ... + (n - 1) * arr_k[n - 1]`. Return the largest of `F(0), ..., F(n - 1)`.

**Example**
```
[4,3,2,6] → 26   (F = 25, 16, 23, 26)
[100]     → 0
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static RotateFunction solution;

TEST(examples) {
    expectEqual(26, solution.maxRotateFunction({4, 3, 2, 6}));
    expectEqual(0, solution.maxRotateFunction({100}));
    expectEqual(-1, solution.maxRotateFunction({-1, -2}));
    expectEqual(330, solution.maxRotateFunction({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
}
""",
    versions=[
        dict(
            name='Compute every rotation',
            idea='Evaluate F for each rotation from the start.',
            approach=r"""
**Direct definition.** For rotation `k`, the element with factor `i` is `nums[(i - k + n) % n]`.

* Time: **O(n²)** — n rotations with n terms.
* Space: **O(1)**
""",
            code=r"""
class RotateFunction {
public:
    int maxRotateFunction(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = INT_MIN;
        for (int k = 0; k < n; ++k) {
            int f = 0;
            for (int i = 0; i < n; ++i) f += i * nums[(i - k + n) % n];
            best = std::max(best, f);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const n = a.length; let b = -Infinity; A.step('Rotate and add up each time.', A.arr('nums', a)); for (let k = 0; k < n; k++) { const r = a.map((_, i) => a[(i - k + n) % n]), f = r.reduce((t, x, i) => t + i * x, 0); b = Math.max(b, f); A.step(`F(${k}) = ${r.map((x, i) => `${i}·${x}`).join(' + ')} = ${f}.`, A.arr(`rotation ${k}`, r), A.vars({ F: f, best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[4,3,2,6]', () => run([4, 3, 2, 6]));
""",
        ),
        dict(
            name='Update from the previous rotation',
            idea='One rotation raises every factor by 1, except for the last element, whose factor falls to 0.',
            approach=r"""
**Difference between neighbours.** Going from `F(k - 1)` to `F(k)`, all elements get a factor one larger, which adds `sum`. The element that was last had factor `n - 1` and gets 0, so take off `n` times its value: `F(k) = F(k - 1) + sum - n * nums[n - k]`.

* Time: **O(n)** — O(1) per rotation.
* Space: **O(1)**
""",
            code=r"""
class RotateFunction {
public:
    int maxRotateFunction(const std::vector<int>& nums) {
        int n = std::ssize(nums), sum = 0, f = 0;
        for (int i = 0; i < n; ++i) {
            sum += nums[i];
            f += i * nums[i];
        }
        int best = f;
        for (int k = 1; k < n; ++k) {
            f += sum - n * nums[n - k];
            best = std::max(best, f);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, S = a.reduce((x, y) => x + y); let f = a.reduce((t, x, i) => t + i * x, 0), b = f; A.step(`F(0) = ${a.map((x, i) => `${i}·${x}`).join(' + ')} = ${f}. The sum of all numbers is ${S}.`, A.arr('rotation 0', a), A.vars({ F: f, best: b })); for (let k = 1; k < n; k++) { const l = a[n - k], o = f; f += S - n * l; b = Math.max(b, f); A.step(`Rotation ${k}: ${o} + ${S} − ${n} · ${l} = ${f}.`, A.arr(`rotation ${k}`, [...a.slice(n - k), ...a.slice(0, n - k)], { hl: { 0: 'cur' } }), A.vars({ F: f, best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[4,3,2,6]', () => run([4, 3, 2, 6]));
A.scenario('With negative numbers', '[3,-1,5,0,2]', () => run([3, -1, 5, 0, 2]));
""",
        ),
    ],
)
