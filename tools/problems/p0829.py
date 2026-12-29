"""829. Consecutive Numbers Sum"""

PROBLEM = dict(
    num=829,
    slug='consecutive-numbers-sum',
    title='Consecutive Numbers Sum',
    diff='Hard',
    topic='Math',
    spec=r"""
Return in how many ways `n` can be written as a sum of consecutive positive integers (a single number counts as well).

**Example**
```
5  → 2   (5, 2 + 3)
9  → 3   (9, 4 + 5, 2 + 3 + 4)
15 → 4
```

**Constraints**
* `1 <= n <= 10^9`
""",
    test=r"""
static ConsecutiveNumbersSum solution;

TEST(examples) {
    expectEqual(2, solution.consecutiveNumbersSum(5));
    expectEqual(3, solution.consecutiveNumbersSum(9));
    expectEqual(4, solution.consecutiveNumbersSum(15));
    expectEqual(1, solution.consecutiveNumbersSum(16));
    expectEqual(6, solution.consecutiveNumbersSum(90));
}
""",
    versions=[
        dict(
            name='Try every length',
            idea='For each number of terms, check whether the first term is a whole number.',
            approach=r"""
**Solve for the first term.** `k` terms starting at `a` give `k·a + k(k - 1)/2`. So `n - k(k - 1)/2` must be positive and divisible by `k`. The number of terms is at most about √(2n).

* Time: **O(√n)** — all possible lengths.
* Space: **O(1)**
""",
            code=r"""
class ConsecutiveNumbersSum {
public:
    int consecutiveNumbersSum(int n) {
        int ways = 0;
        for (int k = 1, rest = n; rest > 0; rest -= k++)
            if (rest % k == 0) ++ways;
        return ways;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let w = 0; A.step(`Try every number of terms for ${n}.`, A.vars({ n })); for (let k = 1, r = n; r > 0; r -= k++) { const ok = r % k === 0; if (ok) w++; A.step(`${k} term${k > 1 ? 's' : ''}: ${n} − ${k * (k - 1) / 2} = ${r}, ${ok ? `divisible by ${k}: first term ${r / k}` : `not divisible by ${k}`}.`, A.arr('terms', ok ? [...Array(k).keys()].map(i => r / k + i) : [], { noIdx: true }), A.vars({ ways: w })); } A.step(`${w} ways.`, A.text('Result', w, 'ok'));
}
A.scenario('Two prime factors', 'n = 15', () => run(15));
A.scenario('A power of two', 'n = 16', () => run(16));
""",
        ),
        dict(
            name='Count odd divisors',
            idea='Each odd divisor of n belongs to exactly one way of writing n as a sum of consecutive numbers.',
            approach=r"""
**Odd divisors.** A sum of `k` numbers with the first `a` is `k(2a + k - 1) / 2`. The factors `k` and `2a + k - 1` of `2n` have different parity, and every odd divisor of `n` leads to exactly one such pair. The number of odd divisors is the product of `exponent + 1` over the odd prime factors.

* Time: **O(√n)** — trial division.
* Space: **O(1)**
""",
            code=r"""
class ConsecutiveNumbersSum {
public:
    int consecutiveNumbersSum(int n) {
        while (n % 2 == 0) n /= 2;
        int ways = 1;
        for (int p = 3; p * p <= n; p += 2) {
            int exponent = 0;
            for (; n % p == 0; n /= p) ++exponent;
            ways *= exponent + 1;
        }
        return n > 1 ? ways * 2 : ways;
    }
};
""",
            trace=r"""
function run(n) {
  const N = n; A.step(`Factor ${n} and count its odd divisors.`, A.vars({ n })); while (n % 2 === 0) n /= 2; A.step(n === N ? 'It is odd already.' : `Remove all factors 2: ${n} remains.`, A.vars({ n })); let w = 1; for (let p = 3; p * p <= n; p += 2) { let e = 0; while (n % p === 0) { n /= p; e++; } w *= e + 1; A.step(e ? `${p} divides it ${e} time${e > 1 ? 's' : ''}: times ${e + 1}.` : `${p} does not divide it.`, A.vars({ p, rest: n, ways: w })); } if (n > 1) { w *= 2; A.step(`The rest ${n} is a prime: times 2.`, A.vars({ ways: w })); } const L = []; for (let k = 1; k * (k + 1) / 2 <= N; k++) { const r = N - k * (k - 1) / 2; if (r % k === 0) L.push([...Array(k).keys()].map(i => r / k + i).join(' + ')); } A.step('These are the sums.', A.arr('sums', L, { noIdx: true })); A.step(`${w} ways.`, A.text('Result', w, 'ok'));
}
A.scenario('Two prime factors', 'n = 15', () => run(15));
A.scenario('An even number', 'n = 90', () => run(90));
""",
        ),
    ],
)
