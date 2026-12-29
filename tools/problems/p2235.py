"""2235. Add Two Integers"""

PROBLEM = dict(
    num=2235,
    slug='add-two-integers',
    title='Add Two Integers',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the sum of `num1` and `num2`.

**Example**
```
12, 5  → 17
-10, 4 → -6
```

**Constraints**
* `-100 <= num1, num2 <= 100`
""",
    test=r"""
static AddTwoIntegers solution;

TEST(examples) {
    expectEqual(17, solution.sum(12, 5));
    expectEqual(-6, solution.sum(-10, 4));
    expectEqual(0, solution.sum(-7, 7));
    expectEqual(-200, solution.sum(-100, -100));
}
""",
    versions=[
        dict(
            name='Bitwise addition',
            idea='XOR adds without carry; AND shifted left is the carry.',
            approach=r"""
**What the processor does.** `a ^ b` adds each bit without carry, `(a & b) << 1` is the carry. Repeat with these two numbers until no carry is left. This also works for negative numbers in two's complement.

* Time: **O(1)** — at most 32 rounds.
* Space: **O(1)**
""",
            code=r"""
class AddTwoIntegers {
public:
    int sum(int num1, int num2) {
        while (num2 != 0) {
            int carry = (num1 & num2) << 1;
            num1 ^= num2;
            num2 = carry;
        }
        return num1;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(a, b) {
  const W = 8, f = x => (x & 255).toString(2).padStart(W, '0'); A.step(`${a} and ${b} in binary (last 8 bits).`, A.chars('a', f(a)), A.chars('b', f(b))); while (b) { const c = (a & b) << 1, x = a ^ b; A.step('XOR gives the sum without carry, AND shifted by one the carry.', A.chars('a', f(a)), A.chars('b', f(b)), A.chars('a xor b', f(x), { hl: Object.fromEntries([...f(x)].map((q, i) => [i, q === '1' ? 'ok' : ''])) }), A.chars('carry', f(c), { hl: Object.fromEntries([...f(c)].map((q, i) => [i, q === '1' ? 'cur' : ''])) })); a = x; b = c; } A.step('No carry is left.', A.chars('sum', f(a))); A.step(`Sum: ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('Several carries', '15 and 6', () => run(15, 6));
A.scenario('One negative', '-10 and 4', () => run(-10, 4));
""",
        ),
        dict(
            name='The plus operator',
            idea='The language does it.',
            approach=r"""
**Built-in addition.** Nothing to do but add; no overflow is possible in this range.

* Time: **O(1)** — one addition.
* Space: **O(1)**
""",
            code=r"""
class AddTwoIntegers {
public:
    int sum(int num1, int num2) { return num1 + num2; }
};
""",
            trace=r"""
function run(a, b) {
  const lo = Math.min(0, a, a + b) - 1, hi = Math.max(0, a, a + b) + 1, L = [...Array(hi - lo + 1).keys()].map(i => lo + i), at = v => v - lo; A.step('Think of a number line.', A.arr('number line', L, { noIdx: true, hl: { [at(0)]: 'cur' } })); A.step(`Go from 0 to ${a}.`, A.arr('number line', L, { noIdx: true, range: [at(Math.min(0, a)), at(Math.max(0, a))], hl: { [at(a)]: 'cur' } })); A.step(`From there, ${Math.abs(b)} step${Math.abs(b) === 1 ? '' : 's'} to the ${b < 0 ? 'left' : 'right'}.`, A.arr('number line', L, { noIdx: true, range: [at(Math.min(a, a + b)), at(Math.max(a, a + b))], hl: { [at(a + b)]: 'ok' } })); A.step(`${a} + ${b < 0 ? `(${b})` : b} = ${a + b}.`, A.vars({ num1: a, num2: b })); A.step(`Sum: ${a + b}.`, A.text('Result', a + b, 'ok'));
}
A.scenario('Both positive', '5 and 4', () => run(5, 4));
A.scenario('One negative', '-6 and 4', () => run(-6, 4));
""",
        ),
    ],
)
