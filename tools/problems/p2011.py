"""2011. Final Value of Variable After Performing Operations"""

PROBLEM = dict(
    num=2011,
    slug='final-value-of-variable-after-performing-operations',
    title='Final Value of Variable After Performing Operations',
    diff='Easy',
    topic='Simulation',
    spec=r"""
The operations `++X` and `X++` increase X by 1, `--X` and `X--` decrease it by 1. X begins with 0. Return the final value.

**Example**
```
["--X","X++","X++"]       → 1
["X++","++X","--X","X--"] → 0
```

**Constraints**
* up to `100` operations
""",
    test=r"""
static VariableOperations solution;

TEST(examples) {
    expectEqual(1, solution.finalValueAfterOperations({"--X", "X++", "X++"}));
    expectEqual(3, solution.finalValueAfterOperations({"++X", "++X", "X++"}));
    expectEqual(0, solution.finalValueAfterOperations({"X++", "++X", "--X", "X--"}));
}
""",
    versions=[
        dict(
            name='Compare the texts',
            idea='Handle the four operations with a switch.',
            approach=r"""
**Direct translation.** Easy to extend by further operations.

* Time: **O(n)** — one comparison of short texts per operation.
* Space: **O(1)**
""",
            code=r"""
class VariableOperations {
public:
    int finalValueAfterOperations(const std::vector<std::string>& operations) {
        int x = 0;
        for (const std::string& operation : operations) {
            if (operation == "++X" || operation == "X++") {
                ++x;
            } else if (operation == "--X" || operation == "X--") {
                --x;
            } else {
                throw std::invalid_argument(operation);
            }
        }
        return x;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(O) {
  let x = 0; A.step('Carry out one operation after the other.', A.arr('operations', O), A.vars({ X: x })); O.forEach((o, i) => { const u = o.includes('+'); x += u ? 1 : -1; A.step(`${o} ${u ? 'increases' : 'decreases'} X to ${x}.`, A.arr('operations', O, { hl: { [i]: u ? 'ok' : 'bad' } }), A.vars({ X: x })); }); A.step(`X is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up and down', '4 operations', () => run(['X++', '++X', '--X', 'X--']));
""",
        ),
        dict(
            name='Look at the middle character',
            idea='The character at index 1 is the sign in every operation.',
            approach=r"""
**Common position.** In all four texts, the middle character is `+` or `-`. The ASCII codes are 43 and 45, so `44 - code` is directly +1 or -1.

* Time: **O(n)** — one character per operation.
* Space: **O(1)**
""",
            code=r"""
class VariableOperations {
public:
    int finalValueAfterOperations(const std::vector<std::string>& operations) {
        int x = 0;
        for (const std::string& operation : operations) x += 44 - operation[1];
        return x;
    }
};
""",
            trace=r"""
function run(O) {
  let x = 0; A.step('The middle character decides.', A.arr('operations', O), A.vars({ X: x })); O.forEach((o, i) => { const c = o.charCodeAt(1); x += 44 - c; A.step(`${o}: 44 − ${c} = ${44 - c}.`, A.arr('operations', O, { hl: { [i]: 'cur' } }), A.chars('operation', o, { hl: { 1: c === 43 ? 'ok' : 'bad' } }), A.vars({ X: x })); }); A.step(`X is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up and down', '4 operations', () => run(['X++', '++X', '--X', 'X--']));
A.scenario('Mostly up', '3 operations', () => run(['--X', 'X++', 'X++']));
""",
        ),
    ],
)
