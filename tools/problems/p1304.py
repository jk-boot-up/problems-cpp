"""1304. Find N Unique Integers Sum up to Zero"""

PROBLEM = dict(
    num=1304,
    slug='find-n-unique-integers-sum-up-to-zero',
    title='Find N Unique Integers Sum up to Zero',
    diff='Easy',
    topic='Math',
    spec=r"""
Return any array of `n` **distinct** integers that add up to 0.

**Example**
```
n = 5 → [-2,-1,0,1,2]   (any valid answer is accepted)
n = 1 → [0]
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static SumZero solution;

TEST(valid) {
    for (int n : {1, 2, 3, 5, 10, 1000}) {
        std::vector<int> a = solution.sumZero(n);
        expectEqual(n, std::ssize(a));
        expectEqual(0, std::accumulate(a.begin(), a.end(), 0));
        expectEqual(n, std::ssize(asSet(a)));
    }
}
""",
    versions=[
        dict(
            name='Symmetric pairs',
            idea='Pair each k with −k; add a 0 when n is odd.',
            approach=r"""
**Mirror pairs.** Put `k` and `-k` for `k = 1..n/2`; each pair cancels. If `n` is odd, the remaining slot holds `0`.

* Time: **O(n)** — one step per pair.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class SumZero {
public:
    std::vector<int> sumZero(int n) {
        std::vector<int> out(n);
        for (int k = 1, i = 0; k <= n / 2; ++k) {
            out[i++] = k;
            out[i++] = -k;
        }
        return out;
    }
};
""",
            trace=r"""
function run(n) {
  const out = new Array(n).fill('·');
  A.step(`Build ${n} distinct numbers that cancel out.`, A.arr('result', out));
  let i = 0;
  for (let k = 1; k <= Math.floor(n / 2); k++) { out[i++] = k; out[i++] = -k; A.step(`Add the pair ${k} and −${k}: they sum to 0.`, A.arr('result', out, { hl: { [i - 2]: 'ok', [i - 1]: 'ok' } }), A.vars({ sum: 0 })); }
  if (n % 2) { out[i] = 0; A.step('n is odd: the last slot is 0.', A.arr('result', out, { hl: { [i]: 'cur' } })); }
  A.step(`[${out}] sums to 0.`, A.text('Result', `[${out}]`, 'ok'));
}
A.scenario('Odd n', 'n = 5', () => run(5));
A.scenario('Even n', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Balance with the last number',
            idea='Take 1 to n - 1 and the negative of their sum.',
            approach=r"""
**One number repairs everything.** The first numbers are different and positive. Their negative sum is negative, or 0 for `n = 1`, so it is different from all others.

* Time: **O(n)** — one step per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SumZero {
public:
    std::vector<int> sumZero(int n) {
        std::vector<int> out(n);
        for (int i = 1; i < n; ++i) {
            out[i - 1] = i;
            out[n - 1] -= i;
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const O = Array(n).fill(''); let s = 0; O[n - 1] = 0; A.step('The last place collects the negative sum.', A.arr('out', O)); for (let i = 1; i < n; i++) { O[i - 1] = i; s += i; O[n - 1] = -s; A.step(`Add ${i}: the last number becomes ${-s}.`, A.arr('out', O, { hl: { [i - 1]: 'ok', [n - 1]: 'cur' } })); } A.step(`${n} different number${n > 1 ? 's' : ''} with the sum 0.`, A.arr('Result', O));
}
A.scenario('Five numbers', 'n = 5', () => run(5));
A.scenario('Two numbers', 'n = 2', () => run(2));
""",
        ),
    ],
)
