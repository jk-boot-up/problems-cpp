"""1342. Number of Steps to Reduce a Number to Zero"""

PROBLEM = dict(
    num=1342,
    slug='number-of-steps-to-reduce-a-number-to-zero',
    title='Number of Steps to Reduce a Number to Zero',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Repeatedly halve `num` if it is even, or subtract 1 if it is odd, until it is 0. Return the number of steps.

**Example**
```
14 → 6,   8 → 4,   123 → 12
```

**Constraints**
* `0 <= num <= 10^6`
""",
    test=r"""
static StepsToZero solution;

static void steps(int num, int expected) { expectEqual(expected, solution.numberOfSteps(num)); }

TEST(stepsTable) {
    steps(14, 6);
    steps(8, 4);
    steps(123, 12);
    steps(0, 0);
}
""",
    versions=[
        dict(
            name='Simulation',
            idea='Each 1 bit costs a subtraction, and every bit except the top one costs a halving.',
            approach=r"""
**Simulate.** At most about 2·log₂(num) steps. (Equivalently: bit length − 1 + number of 1 bits.)

* Time: **O(log n)** — number of bits.
* Space: **O(1)** — a counter.
""",
            code=r"""
class StepsToZero {
public:
    int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            num = num % 2 == 0 ? num / 2 : num - 1;
            ++steps;
        }
        return steps;
    }
};
""",
            trace=r"""
function run(n) {
  let steps = 0;
  while (n > 0) { const even = n % 2 === 0, nx = even ? n / 2 : n - 1; steps++; A.step(`${n} is ${even ? 'even: halve it' : 'odd: subtract 1'} → ${nx}.`, A.vars({ num: nx, steps }), A.arr('binary', nx.toString(2).split(''), { noIdx: true })); n = nx; }
  A.step(`${steps} steps.`, A.text('Result', steps, 'ok'));
}
A.scenario('num = 14', '14 → 0', () => run(14));
""",
        ),
        dict(
            name='Read the bits',
            idea='Each 1 costs a subtraction, each place after the first one a division.',
            approach=r"""
**Formula.** Dividing removes the last bit, which must be 0; subtracting turns a last 1 into 0. So the number of steps is the number of ones plus the length of the binary number minus 1. Zero needs no step.

* Time: **O(1)** — two processor instructions.
* Space: **O(1)**
""",
            code=r"""
class StepsToZero {
public:
    int numberOfSteps(int num) {
        if (num == 0) return 0;
        return std::popcount(static_cast<unsigned>(num)) + 31 - std::countl_zero(static_cast<unsigned>(num));
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(n) {
  const b = n.toString(2), k = [...b].filter(c => c === '1').length; A.step(`${n} in binary.`, A.chars('bits', b)); A.step(`${k} one${k === 1 ? '' : 's'}: ${k} subtraction${k === 1 ? '' : 's'}.`, A.chars('bits', b, { hl: Object.fromEntries([...b].map((c, i) => [i, c]).filter(p => p[1] === '1').map(p => [p[0], 'ok'])) })); A.step(`${b.length} places: ${b.length - 1} division${b.length === 2 ? '' : 's'} until one place is left.`, A.chars('bits', b, { hl: Object.fromEntries([...b].map((_, i) => [i, 'cur']).slice(1)) })); A.step(`${k} + ${b.length - 1} = ${k + b.length - 1}.`, A.text('Result', k + b.length - 1, 'ok'));
}
A.scenario('Even number', 'num = 14', () => run(14));
A.scenario('Larger number', 'num = 123', () => run(123));
""",
        ),
    ],
)
