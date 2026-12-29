"""1404. Number of Steps to Reduce a Number in Binary Representation to One"""

PROBLEM = dict(
    num=1404,
    slug='number-of-steps-to-reduce-a-number-in-binary-representation-to-one',
    title='Number of Steps to Reduce a Number in Binary Representation to One',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
`s` is a number in binary. If it is even, divide it by 2; if it is odd, add 1. Return the number of steps until it is 1.

**Example**
```
"1101" → 6   (13, 14, 7, 8, 4, 2, 1)
"10"   → 1
"1"    → 0
```

**Constraints**
* `1 <= s.length <= 500`
""",
    test=r"""
static StepsToOne solution;

TEST(examples) {
    expectEqual(6, solution.numSteps("1101"));
    expectEqual(1, solution.numSteps("10"));
    expectEqual(0, solution.numSteps("1"));
    expectEqual(9, solution.numSteps("11111111"));
}
""",
    versions=[
        dict(
            name='Simulate on the digits',
            idea='Apply both rules directly to the binary string.',
            approach=r"""
**Do what the task says.** An even number loses its last character. For an odd one, add 1 with the usual carry through the trailing ones.

* Time: **O(n²)** — each addition may touch all digits.
* Space: **O(n)** — the changing number.
""",
            code=r"""
class StepsToOne {
public:
    int numSteps(const std::string& s) {
        std::string b = s;
        int steps = 0;
        for (; std::ssize(b) > 1; ++steps) {
            if (b.back() == '0') {
                b.pop_back();
                continue;
            }
            int i = std::ssize(b) - 1;
            while (i >= 0 && b[i] == '1') b[i--] = '0';
            if (i >= 0) b[i] = '1';
            else b.insert(b.begin(), '1');
        }
        return steps;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let v = parseInt(s, 2), n = 0; A.step(`Start with ${v}.`, A.chars('binary', s)); while (v > 1) { const e = v % 2 === 0; v = e ? v / 2 : v + 1; n++; A.step(e ? `Even: drop the last bit, giving ${v}.` : `Odd: add 1, giving ${v}.`, A.chars('binary', v.toString(2), { hl: { [v.toString(2).length - 1]: e ? 'ok' : 'cur' } }), A.vars({ value: v, steps: n })); } A.step(`${n} steps.`, A.text('Result', n, 'ok'));
}
A.scenario('Thirteen', '"1101"', () => run('1101'));
""",
        ),
        dict(
            name='Count with a carry',
            idea='Read the bits from the right: a bit that becomes 1 with the carry costs two steps, otherwise one.',
            approach=r"""
**No big arithmetic.** Dividing removes the last bit. Adding 1 to an odd number creates a carry that stays from then on. Look at `bit + carry`: if it is 1, the number is odd: add and divide, two steps, and the carry is 1. If it is 0 or 2, only divide. At the first bit, a carry turns `1` into `10`,
which costs one more division.

* Time: **O(n)** — one pass over the bits.
* Space: **O(1)**
""",
            code=r"""
class StepsToOne {
public:
    int numSteps(const std::string& s) {
        int steps = 0, carry = 0;
        for (int i = std::ssize(s) - 1; i > 0; --i) {
            if (s[i] - '0' + carry == 1) {
                steps += 2;
                carry = 1;
            } else ++steps;
        }
        return steps + carry;
    }
};
""",
            trace=r"""
function run(s) {
  let c = 0, n = 0; A.step('Read the bits from the right with a carry.', A.chars('s', s), A.vars({ carry: 0, steps: 0 })); for (let i = s.length - 1; i > 0; i--) { const v = +s[i] + c; if (v === 1) { n += 2; const o = c; c = 1; A.step(`${s[i]} with carry ${o} is odd: add 1 and divide, two steps. The carry is 1.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.vars({ carry: c, steps: n })); } else { n++; A.step(`${s[i]} with carry ${c} is even: divide, one step.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.vars({ carry: c, steps: n })); } } A.step(c ? 'The first bit with the carry is 10: one more division.' : 'The first bit is 1: done.', A.chars('s', s, { hl: { 0: 'cur' } }), A.vars({ carry: c, steps: n + c })); A.step(`${n + c} steps.`, A.text('Result', n + c, 'ok'));
}
A.scenario('Thirteen', '"1101"', () => run('1101'));
A.scenario('Even number', '"10100"', () => run('10100'));
""",
        ),
    ],
)
