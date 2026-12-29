"""2169. Count Operations to Obtain Zero"""

PROBLEM = dict(
    num=2169,
    slug='count-operations-to-obtain-zero',
    title='Count Operations to Obtain Zero',
    diff='Easy',
    topic='Math',
    spec=r"""
In each operation, subtract the smaller number from the larger one (`num2` from `num1` if they are equal). Return the number of operations until one of them is 0.

**Example**
```
2, 3   → 3
10, 10 → 1
```

**Constraints**
* `0 <= num1, num2 <= 10^5`
""",
    test=r"""
static OperationsToZero solution;

TEST(examples) {
    expectEqual(3, solution.countOperations(2, 3));
    expectEqual(1, solution.countOperations(10, 10));
    expectEqual(0, solution.countOperations(0, 5));
    expectEqual(100000, solution.countOperations(100000, 1));
}
""",
    versions=[
        dict(
            name='Subtract step by step',
            idea='Carry out every operation.',
            approach=r"""
**Simulation.** With `num2 = 1`, every step only subtracts 1.

* Time: **O(max(a, b))** — at most this many subtractions.
* Space: **O(1)**
""",
            code=r"""
class OperationsToZero {
public:
    int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            if (num1 >= num2) num1 -= num2;
            else num2 -= num1;
            ++operations;
        }
        return operations;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, b) {
  let o = 0; A.step(`Begin with ${a} and ${b}.`, A.vars({ num1: a, num2: b })); while (a && b) { const f = a >= b, x = f ? a : b, y = f ? b : a; if (f) a -= b; else b -= a; o++; A.step(`${x} − ${y} = ${x - y}.`, A.vars({ num1: a, num2: b, operations: o })); } A.step('One number is 0.', A.vars({ num1: a, num2: b })); A.step(`${o} operations.`, A.text('Result', o, 'ok'));
}
A.scenario('Several rounds', '7 and 24', () => run(7, 24));
A.scenario('Small numbers', '2 and 3', () => run(2, 3));
""",
        ),
        dict(
            name="Euclid's algorithm",
            idea='Subtracting the same number again and again is a division.',
            approach=r"""
**Whole blocks.** The smaller number can be subtracted `a / b` times before the roles change; `a % b` is left. This is exactly the algorithm for the greatest common divisor, with the quotients added up.

* Time: **O(log min(a, b))** — the smaller number is at least halved every two steps.
* Space: **O(1)**
""",
            code=r"""
class OperationsToZero {
public:
    int countOperations(int num1, int num2) {
        int operations = 0;
        while (num1 > 0 && num2 > 0) {
            operations += num1 / num2;
            int rest = num1 % num2;
            num1 = num2;
            num2 = rest;
        }
        return operations;
    }
};
""",
            trace=r"""
function run(a, b) {
  let o = 0; A.step(`Begin with ${a} and ${b}.`, A.vars({ num1: a, num2: b })); while (a && b) { const q = Math.floor(a / b), r = a % b; o += q; A.step(q ? `${b} fits ${q} time${q > 1 ? 's' : ''} into ${a}: ${q} operation${q > 1 ? 's' : ''} at once.` : `${a} is smaller than ${b}: only swap.`, A.vars({ num1: a, num2: b, operations: o })); a = b; b = r; A.step(`Continue with ${a} and ${b}.`, A.vars({ num1: a, num2: b, operations: o })); } A.step('One number is 0.', A.vars({ operations: o })); A.step(`${o} operations.`, A.text('Result', o, 'ok'));
}
A.scenario('Several rounds', '7 and 24', () => run(7, 24));
A.scenario('One is a multiple', '3 and 12', () => run(3, 12));
""",
        ),
    ],
)
