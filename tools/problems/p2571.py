"""2571. Minimum Operations to Reduce an Integer to 0"""

PROBLEM = dict(
    num=2571,
    slug='minimum-operations-to-reduce-an-integer-to-0',
    title='Minimum Operations to Reduce an Integer to 0',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
In one operation, add or subtract a power of 2. Return the fewest operations that turn `n` into 0.

**Example**
```
39 → 3   (39 + 1 = 40, − 8 = 32, − 32 = 0)
54 → 3
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static ReduceIntegerToZero solution;

TEST(examples) {
    expectEqual(3, solution.minOperations(39));
    expectEqual(3, solution.minOperations(54));
    expectEqual(1, solution.minOperations(64));
    expectEqual(2, solution.minOperations(7));
}
""",
    versions=[
        dict(
            name='Try both operations',
            idea='Remove trailing zeros; for an odd number, try adding and subtracting 1.',
            approach=r"""
**Recursion.** Halving costs nothing, because the powers can be shifted too. An odd number needs an operation with 1, in one of the two directions. Both results are even and roughly half as large.

* Time: **O(n)** — two branches on each of up to log n levels.
* Space: **O(log n)** — recursion depth.
""",
            code=r"""
class ReduceIntegerToZero {
public:
    int minOperations(int n) {
        while (n % 2 == 0) n /= 2;
        if (n == 1) return 1;
        return 1 + std::min(minOperations(n + 1), minOperations(n - 1));
    }
};
""",
            tc='n',
            sc='logn',
            trace=r"""
function run(n) {
  A.step('Halve while even; then try +1 and −1.', A.vars({ n })); let k = 0; const f = (x, d) => { const o = x; while (x % 2 === 0) x /= 2; if (x === 1) { if (k++ < 40) A.step(`${o === x ? '' : `${o} is halved to 1: `}one last operation.`, A.vars({ depth: d, x: o, operations: 1 })); return 1; } if (k++ < 40) A.step(`${o === x ? x : `${o} is halved to ${x}`}: try ${x + 1} and ${x - 1}.`, A.vars({ depth: d, x })); const p = f(x + 1, d + 1), q = f(x - 1, d + 1); if (k++ < 40) A.step(`${x}: 1 + min(${p}, ${q}) = ${1 + Math.min(p, q)}.`, A.vars({ depth: d, x, operations: 1 + Math.min(p, q) })); return 1 + Math.min(p, q); }; const r = f(n, 0); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Small number', 'n = 13', () => run(13));
""",
        ),
        dict(
            name='Greedy on the last two bits',
            idea='A single 1 is subtracted; at the end of a run of 1s, adding is better.',
            approach=r"""
**Look at the last two bits.** Drop trailing zeros. If the number ends in `11`, adding 1 clears the whole run with one operation; if it ends in `01`, subtract 1. For 3 both ways cost the same.

* Time: **O(log n)** — each bit once.
* Space: **O(1)**
""",
            code=r"""
class ReduceIntegerToZero {
public:
    int minOperations(int n) {
        int operations = 0;
        while (n > 0) {
            if (n % 2 == 0) {
                n /= 2;
                continue;
            }
            n += n % 4 == 3 ? 1 : -1;
            ++operations;
        }
        return operations;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  let c = 0; A.step(`${n} in binary.`, A.chars('n', n.toString(2))); while (n) { const b = n.toString(2), L = b.length; if (n % 2 === 0) { n /= 2; A.step(`The last bit is 0: drop it.`, A.chars('n', n.toString(2)), A.vars({ n, operations: c })); continue; } const up = n % 4 === 3; c++; const o = n; n += up ? 1 : -1; A.step(up ? `Ends in 11: add 1, ${o} → ${n}.` : `Ends in a single 1: subtract 1, ${o} → ${n}.`, A.chars('before', b, { hl: up ? { [L - 1]: 'cur', [L - 2]: 'cur' } : { [L - 1]: 'cur' } }), A.chars('after', n.toString(2)), A.vars({ operations: c })); } A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('A run of ones', 'n = 39', () => run(39));
A.scenario('Ones near the top', 'n = 54', () => run(54));
""",
        ),
        dict(
            name='Bits of n xor 3n',
            idea='Runs of 1s are cheaper to round up; the number of steps equals the bits in which n and 3n differ.',
            approach=r"""
**Non-adjacent form.** The fewest powers of 2 with signs are given by a form in which no two neighbouring digits are nonzero. Its nonzero digits stand exactly where `n` and `3n` differ (shifted by one place). So count the 1 bits of `n ^ 3n`.

* Time: **O(1)** — a few machine operations.
* Space: **O(1)**
""",
            code=r"""
class ReduceIntegerToZero {
public:
    int minOperations(int n) { return std::popcount(static_cast<unsigned>(n ^ (3 * n))); }
};
""",
            trace=r"""
function run(n) {
  const W = (3 * n).toString(2).length, b = x => x.toString(2).padStart(W, '0'); A.step(`n = ${n}, 3n = ${3 * n}.`, A.chars('n', b(n)), A.chars('3n', b(3 * n))); const x = n ^ (3 * n), s = b(x), hl = Object.fromEntries([...s].map((c, i) => [i, c === '1' ? 'ok' : ''])); A.step('Mark the places where both differ.', A.chars('n', b(n), { hl }), A.chars('3n', b(3 * n), { hl }), A.chars('xor', s, { hl })); const t = [...s].map((c, i) => (c === '1' ? (b(3 * n)[i] === '1' ? '+' : '−') + 2 ** (W - 2 - i) : null)).filter(Boolean); A.step('Halve each place value; a 1 in 3n means plus, a 1 in n means minus.', A.arr('signed powers', t, { noIdx: true })); A.step(`Together they are ${n}: ${t.join(' ').replace(/^\+/, '')}.`, A.vars({ n, powers: t.length })); A.step(`${t.length} operations.`, A.text('Result', t.length, 'ok'));
}
A.scenario('A run of ones', 'n = 39', () => run(39));
A.scenario('Ones near the top', 'n = 54', () => run(54));
""",
        ),
    ],
)
