"""400. Nth Digit"""

PROBLEM = dict(
    num=400,
    slug='nth-digit',
    title='Nth Digit',
    diff='Medium',
    topic='Math',
    spec=r"""
Return the `n`-th digit of the sequence `1, 2, 3, …, 9, 10, 11, …` written without gaps.

**Example**
```
3  → 3
11 → 0   (the 0 of 10)
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static NthDigit solution;

TEST(examples) {
    expectEqual(3, solution.findNthDigit(3));
    expectEqual(0, solution.findNthDigit(11));
    expectEqual(9, solution.findNthDigit(9));
    expectEqual(1, solution.findNthDigit(1000000));
    expectEqual(2, solution.findNthDigit(2147483647));
}
""",
    versions=[
        dict(
            name='Go through the numbers',
            idea='Subtract the length of each number until the digit is reached.',
            approach=r"""
**Simulation.** Keep the current number of digits and raise it when a power of ten is passed.

* Time: **O(n)** — up to about `n / 9` numbers for large `n`.
* Space: **O(1)**
""",
            code=r"""
class NthDigit {
public:
    int findNthDigit(int n) {
        int number = 1, digits = 1;
        for (long long limit = 10; n > digits; ++number) {
            n -= digits;
            if (number + 1 == limit) {
                limit *= 10;
                ++digits;
            }
        }
        return std::to_string(number)[n - 1] - '0';
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let r = n, x = 1; const S = []; A.step(`Write the numbers until ${n} digits are reached.`, A.vars({ rest: r })); while (r > String(x).length) { r -= String(x).length; S.push(x); A.step(`Pass ${x}: ${r} digit${r === 1 ? '' : 's'} to go.`, A.arr('numbers', S, { noIdx: true, hl: { [S.length - 1]: 'cur' } }), A.vars({ rest: r })); x++; } A.step(`Digit ${r} of ${x} is ${String(x)[r - 1]}.`, A.chars('number', String(x), { hl: { [r - 1]: 'ok' } }), A.text('Result', String(x)[r - 1], 'ok'));
}
A.scenario('Two-digit number', 'n = 15', () => run(15));
""",
        ),
        dict(
            name='Skip blocks of equal length',
            idea='There are 9 numbers with one digit, 90 with two, 900 with three, and so on.',
            approach=r"""
**Three steps.** Subtract the blocks `9 · 1`, `90 · 2`, `900 · 3`, … while `n` lies behind them. In the remaining block of numbers with `d` digits, the number is `first + (n - 1) / d`, and the digit in it has the index `(n - 1) % d`.

* Time: **O(log n)** — at most nine blocks.
* Space: **O(1)**
""",
            code=r"""
class NthDigit {
public:
    int findNthDigit(int n) {
        long long rest = n, first = 1;
        int digits = 1;
        while (rest > 9 * first * digits) {
            rest -= 9 * first * digits;
            first *= 10;
            ++digits;
        }
        long long number = first + (rest - 1) / digits;
        return std::to_string(number)[static_cast<int>((rest - 1) % digits)] - '0';
    }
};
""",
            trace=r"""
function run(n) {
  let r = n, f = 1, d = 1; A.step(`Look for digit number ${n}.`, A.vars({ rest: r })); while (r > 9 * f * d) { r -= 9 * f * d; A.step(`Skip the ${9 * f} numbers with ${d} digit${d > 1 ? 's' : ''}: ${9 * f * d} digits.`, A.vars({ rest: r })); f *= 10; d++; } A.step(`Digit ${r} within the numbers with ${d} digit${d > 1 ? 's' : ''}, which begin at ${f}.`, A.vars({ rest: r, first: f, digits: d })); const x = f + Math.floor((r - 1) / d), i = (r - 1) % d; A.step(`Number: ${f} + ⌊${r - 1} / ${d}⌋ = ${x}.`, A.chars('number', String(x))); A.step(`Index ${r - 1} mod ${d} = ${i}: the digit is ${String(x)[i]}.`, A.chars('number', String(x), { hl: { [i]: 'ok' } }), A.text('Result', String(x)[i], 'ok'));
}
A.scenario('Three-digit number', 'n = 250', () => run(250));
A.scenario('Two-digit number', 'n = 11', () => run(11));
""",
        ),
    ],
)
