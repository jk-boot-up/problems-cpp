"""657. Robot Return to Origin"""

PROBLEM = dict(
    num=657,
    slug='robot-return-to-origin',
    title='Robot Return to Origin',
    diff='Easy',
    topic='Simulation',
    spec=r"""
A robot starts at (0, 0) and moves by `U`, `D`, `L`, `R`. Return whether it ends at (0, 0).

**Example**
```
"UD" → true
"LL" → false
```

**Constraints**
* `1 <= moves.length <= 2 * 10^4`
""",
    test=r"""
static RobotReturnToOrigin solution;

TEST(examples) {
    expectTrue(solution.judgeCircle("UD"));
    expectFalse(solution.judgeCircle("LL"));
    expectTrue(solution.judgeCircle("URDL"));
    expectFalse(solution.judgeCircle("UDL"));
}
""",
    versions=[
        dict(
            name='Compare letter counts',
            idea='There must be as many U as D and as many L as R.',
            approach=r"""
**The order does not matter.** Count the four letters and compare the opposite ones.

* Time: **O(n)** — one pass.
* Space: **O(1)** — four counters.
""",
            code=r"""
class RobotReturnToOrigin {
public:
    bool judgeCircle(const std::string& moves) {
        std::vector<int> count(128);
        for (char c : moves) ++count[c];
        return count['U'] == count['D'] && count['L'] == count['R'];
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(m) {
  const c = { U: 0, D: 0, L: 0, R: 0 }; A.step('Count the moves in every direction.', A.chars('moves', m), A.map('count', c)); [...m].forEach((x, i) => { c[x]++; A.step(`Another ${x}.`, A.chars('moves', m, { hl: { [i]: 'cur' } }), A.map('count', c, { hl: x })); }); const o = c.U === c.D && c.L === c.R; A.step(`U ${c.U}, D ${c.D}; L ${c.L}, R ${c.R}: ${o ? 'balanced' : 'not balanced'}.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Round trip', '"URDDLU"', () => run('URDDLU'));
""",
        ),
        dict(
            name='Follow the position',
            idea='The robot is back if both coordinates are 0 again.',
            approach=r"""
**Two coordinates.** Change `x` or `y` with every move and compare with the start at the end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class RobotReturnToOrigin {
public:
    bool judgeCircle(const std::string& moves) {
        int x = 0, y = 0;
        for (int i = 0; i < std::ssize(moves); ++i) {
            switch (moves[i]) {
                case 'U': ++y; break;
                case 'D': --y; break;
                case 'R': ++x; break;
                default: --x; break;
            }
        }
        return x == 0 && y == 0;
    }
};
""",
            trace=r"""
function run(m) {
  let x = 0, y = 0; const T = {}; const V = () => A.grid('map (start in the middle)', [...Array(5)].map((_, r) => [...Array(5)].map((_, c) => (c - 2 === x && 2 - r === y ? '●' : r === 2 && c === 2 ? '○' : ''))), { hl: { ...T, [`${2 - y},${x + 2}`]: 'cur' } }); A.step('Start in the middle.', V(), A.chars('moves', m)); [...m].forEach((c, i) => { T[`${2 - y},${x + 2}`] = 'sel'; if (c === 'U') y++; else if (c === 'D') y--; else if (c === 'R') x++; else x--; A.step(`${c}: now at (${x}, ${y}).`, V(), A.chars('moves', m, { hl: { [i]: 'cur' } })); }); const o = !x && !y; A.step(o ? 'Back at the start.' : 'Not at the start.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Round trip', '"URDDLU"', () => run('URDDLU'));
A.scenario('Ends elsewhere', '"LUR"', () => run('LUR'));
""",
        ),
    ],
)
