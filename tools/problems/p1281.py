"""1281. Subtract the Product and Sum of Digits of an Integer"""

PROBLEM = dict(
    num=1281,
    slug='subtract-the-product-and-sum-of-digits-of-an-integer',
    title='Subtract the Product and Sum of Digits of an Integer',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the product of the digits of `n` minus their sum.

**Example**
```
234  → 15   (24 − 9)
4421 → 21
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static ProductMinusSum solution;

TEST(examples) {
    expectEqual(15, solution.subtractProductAndSum(234));
    expectEqual(21, solution.subtractProductAndSum(4421));
    expectEqual(0, solution.subtractProductAndSum(7));
    expectEqual(-1, solution.subtractProductAndSum(100000));
}
""",
    versions=[
        dict(
            name='Work on the text',
            idea='Convert the number to a string and read its characters.',
            approach=r"""
**Character by character.** Same calculation with `c - '0'` as the digit.

* Time: **O(log n)** — one step per digit.
* Space: **O(log n)** — the text.
""",
            code=r"""
class ProductMinusSum {
public:
    int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (char c : std::to_string(n)) {
            product *= c - '0';
            sum += c - '0';
        }
        return product - sum;
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n) {
  const s = String(n); let p = 1, t = 0; A.step('Write the number as text.', A.chars('text', s)); [...s].forEach((c, i) => { p *= +c; t += +c; A.step(`Character '${c}' is the digit ${c}.`, A.chars('text', s, { hl: { [i]: 'cur' } }), A.vars({ product: p, sum: t })); }); A.step(`${p} − ${t} = ${p - t}.`, A.text('Result', p - t, 'ok'));
}
A.scenario('Three digits', 'n = 234', () => run(234));
""",
        ),
        dict(
            name='Take off digits',
            idea='Read the digits with modulo 10 and update product and sum together.',
            approach=r"""
**One loop.** `n % 10` is the last digit and `n / 10` removes it.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class ProductMinusSum {
public:
    int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (; n > 0; n /= 10) {
            product *= n % 10;
            sum += n % 10;
        }
        return product - sum;
    }
};
""",
            trace=r"""
function run(n) {
  const s = String(n); let p = 1, t = 0; A.step('Take the digits from the right.', A.chars('n', s), A.vars({ product: 1, sum: 0 })); for (let i = s.length - 1; i >= 0; i--) { p *= +s[i]; t += +s[i]; A.step(`Digit ${s[i]}: multiply and add.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.vars({ product: p, sum: t })); } A.step(`${p} − ${t} = ${p - t}.`, A.text('Result', p - t, 'ok'));
}
A.scenario('Three digits', 'n = 234', () => run(234));
A.scenario('With a zero', 'n = 5073', () => run(5073));
""",
        ),
    ],
)
