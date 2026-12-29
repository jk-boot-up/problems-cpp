"""1041. Robot Bounded In Circle"""

PROBLEM = dict(
    num=1041,
    slug='robot-bounded-in-circle',
    title='Robot Bounded In Circle',
    diff='Medium',
    topic='Simulation',
    spec=r"""
A robot starts at `(0, 0)` facing north. `G` moves one step, `L` and `R` turn by 90°. It repeats the `instructions` forever. Return whether it always stays within some circle.

**Example**
```
"GGLLGG" → true
"GG"     → false
"GL"     → true
```

**Constraints**
* `1 <= instructions.length <= 100`
""",
    test=r"""
static RobotBoundedInCircle solution;

TEST(examples) {
    expectTrue(solution.isRobotBounded("GGLLGG"));
    expectFalse(solution.isRobotBounded("GG"));
    expectTrue(solution.isRobotBounded("GL"));
    expectFalse(solution.isRobotBounded("GLRG"));
    expectFalse(solution.isRobotBounded("GLGLGGLGL"));
}
""",
    versions=[
        dict(
            name='Walk four rounds',
            idea='After at most four rounds the robot faces north again; then it must be at the start.',
            approach=r"""
**Simulate.** One round turns the robot by a multiple of 90°, so four rounds always restore the direction. The robot is bounded exactly if it is then back at the origin.

* Time: **O(n)** — four rounds.
* Space: **O(1)**
""",
            code=r"""
class RobotBoundedInCircle {
public:
    bool isRobotBounded(const std::string& instructions) {
        std::vector<std::vector<int>> step = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        int x = 0, y = 0, d = 0;
        for (int round = 0; round < 4; ++round) {
            for (char c : instructions) {
                if (c == 'L') d = (d + 3) % 4;
                else if (c == 'R') d = (d + 1) % 4;
                else {
                    x += step[d][0];
                    y += step[d][1];
                }
            }
        }
        return x == 0 && y == 0;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const D = [[0, 1, 'north'], [1, 0, 'east'], [0, -1, 'south'], [-1, 0, 'west']]; let x = 0, y = 0, d = 0; const P = ['(0, 0)']; A.step('Walk the instructions four times.', A.chars('instructions', s), A.arr('position after each round', P)); for (let r = 1; r <= 4; r++) { for (const c of s) { if (c === 'L') d = (d + 3) % 4; else if (c === 'R') d = (d + 1) % 4; else { x += D[d][0]; y += D[d][1]; } } P.push(`(${x}, ${y})`); A.step(`After round ${r}: at (${x}, ${y}), facing ${D[d][2]}.`, A.arr('position after each round', P, { hl: { [r]: 'cur' } })); } const o = !x && !y; A.step(o ? 'Back at the start: bounded.' : 'Not at the start: it drifts away.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Turned after a round', '"GGL"', () => run('GGL'));
A.scenario('Drifts away', '"GLGR"', () => run('GLGR'));
""",
        ),
        dict(
            name='One round is enough',
            idea='After one round the robot stays bounded if it is back at the start or no longer faces north.',
            approach=r"""
**Direction decides.** If the robot is at the origin after one round, it repeats the same path. If it faces another direction, the shift of each round is turned as well, and after two or four rounds the shifts cancel. Only if it still faces north and has moved does it drift away.

* Time: **O(n)** — one round.
* Space: **O(1)**
""",
            code=r"""
class RobotBoundedInCircle {
public:
    bool isRobotBounded(const std::string& instructions) {
        int x = 0, y = 0, dx = 0, dy = 1;
        for (char c : instructions) {
            if (c == 'G') {
                x += dx;
                y += dy;
            } else {
                int turn = c == 'L' ? 1 : -1, old = dx;
                dx = -dy * turn;
                dy = old * turn;
            }
        }
        return (x == 0 && y == 0) || dy != 1;
    }
};
""",
            trace=r"""
const W = { '0,1': 'north', '-1,0': 'west', '0,-1': 'south', '1,0': 'east' }, AR = { '0,1': '↑', '-1,0': '←', '0,-1': '↓', '1,0': '→' };
function run(s) {
  let x = 0, y = 0, d = [0, 1]; const seen = { '3,3': 'sel' }, V = () => A.grid('map (start in the middle)', Array.from({ length: 7 }, (_, r) => Array.from({ length: 7 }, (_, c) => (r === 3 - y && c === 3 + x ? AR[d] : ''))), { hl: { ...seen, [`${3 - y},${3 + x}`]: 'cur' } }); A.step('Start in the middle, facing north.', V(), A.chars('instructions', s)); [...s].forEach((c, i) => { if (c === 'G') { x += d[0]; y += d[1]; seen[`${3 - y},${3 + x}`] = 'sel'; } else d = c === 'L' ? [-d[1] || 0, d[0]] : [d[1], -d[0] || 0]; A.step(c === 'G' ? `Go one step ${W[d]}.` : `Turn ${c === 'L' ? 'left' : 'right'}: now facing ${W[d]}.`, V(), A.chars('instructions', s, { hl: { [i]: 'cur' } })); }); const o = !x && !y, r = o || W[d] !== 'north'; A.step(`After one round: at (${x}, ${y}), facing ${W[d]}. ${o ? 'Back at the start' : r ? 'Turned, so later rounds cancel the movement' : 'Same direction, so it moves away for ever'}.`, V(), A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Turned after a round', '"GGL"', () => run('GGL'));
A.scenario('Drifts away', '"GLGR"', () => run('GLGR'));
A.scenario('Back at the start', '"GGLLGG"', () => run('GGLLGG'));
""",
        ),
    ],
)
