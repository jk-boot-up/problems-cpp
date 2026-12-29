"""3345. Smallest Divisible Digit Product I"""

PROBLEM = dict(
    num=3345,
    slug='smallest-divisible-digit-product-i',
    title='Smallest Divisible Digit Product I',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the smallest number `>= n` whose product of digits is divisible by `t`.

**Example**
```
n = 10, t = 2 → 10
n = 15, t = 3 → 16
```

**Constraints**
* `1 <= n <= 100`, `1 <= t <= 10`
""",
    test=r"""
static DivisibleDigitProduct solution;

TEST(examples) {
    expectEqual(10, solution.smallestNumber(10, 2));
    expectEqual(16, solution.smallestNumber(15, 3));
    expectEqual(20, solution.smallestNumber(11, 10));
    expectEqual(100, solution.smallestNumber(100, 7));
    expectEqual(7, solution.smallestNumber(1, 7));
}
""",
    versions=[
        dict(
            name='Count up',
            idea='Test one number after the other.',
            approach=r"""
**Simulation.** Compute the product of all digits for each number. After at most ten numbers, one ends with 0.

* Time: **O(1)** — at most ten numbers with up to three digits.
* Space: **O(1)**
""",
            code=r"""
class DivisibleDigitProduct {
public:
    int smallestNumber(int n, int t) {
        while (product(n) % t != 0) ++n;
        return n;
    }

private:
    int product(int x) {
        int product = 1;
        for (; x > 0; x /= 10) product *= x % 10;
        return product;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(n, t) {
  A.step(`Search from ${n} on, divisible by ${t}.`, A.vars({ n, t })); for (let x = n; ; x++) { const D = [...String(x)], p = D.reduce((a, c) => a * +c, 1), o = p % t === 0; A.step(`${D.join(' · ')} = ${p}: ${o ? 'divisible' : 'not divisible'}.`, A.chars('number', String(x), { hl: Object.fromEntries(D.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ product: p, remainder: p % t })); if (o) { A.step('Stop here.', A.vars({ tested: x - n + 1 })); A.step(`${x}.`, A.text('Result', x, 'ok')); return; } } }
A.scenario('A digit fits', 'n = 15, t = 7', () => run(15, 7));
A.scenario('Next multiple of ten', 'n = 11, t = 10', () => run(11, 10));
""",
        ),
        dict(
            name='Choose the last digit',
            idea='Keep the leading digits and search a fitting last digit; the next multiple of ten always works.',
            approach=r"""
**At most ten candidates.** Let `front` be the product of all digits except the last. Try the last digits from the current one up to 9. If none fits, the next number ends with 0, its product is 0, and 0 is divisible by everything.

* Time: **O(1)** — the product once, then up to ten tests.
* Space: **O(1)**
""",
            code=r"""
class DivisibleDigitProduct {
public:
    int smallestNumber(int n, int t) {
        int front = 1;
        for (int rest = n / 10; rest > 0; rest /= 10) front *= rest % 10;
        int tens = n - n % 10;
        for (int last = n % 10; last < 10; ++last)
            if (front * last % t == 0) return tens + last;
        return tens + 10;
    }
};
""",
            trace=r"""
function run(n, t) {
  const D = [...String(n)], f = D.slice(0, -1).reduce((p, c) => p * +c, 1), T = n - n % 10; A.step(`Digits of ${n}; the last one may change.`, A.chars('n', String(n), { hl: { [D.length - 1]: 'cur' } })); A.step(`Product of the leading digits: ${f}.`, A.vars({ front: f, t })); for (let l = n % 10; l < 10; l++) { const o = f * l % t === 0; A.step(`Last digit ${l}: ${f} · ${l} = ${f * l}, ${o ? 'divisible' : 'not divisible'} by ${t}.`, A.chars('candidate', String(T + l), { hl: { [D.length - 1]: o ? 'ok' : 'bad' } })); if (o) { A.step('This is the smallest one.', A.vars({ product: f * l })); A.step(`${T + l}.`, A.text('Result', T + l, 'ok')); return; } } A.step(`No last digit fits: take the next number with a zero, ${T + 10}.`, A.chars('candidate', String(T + 10))); A.step(`${T + 10}.`, A.text('Result', T + 10, 'ok'));
}
A.scenario('A digit fits', 'n = 15, t = 7', () => run(15, 7));
A.scenario('Next multiple of ten', 'n = 11, t = 10', () => run(11, 10));
""",
        ),
    ],
)
