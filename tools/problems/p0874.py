"""874. Walking Robot Simulation"""

PROBLEM = dict(
    num=874,
    slug='walking-robot-simulation',
    title='Walking Robot Simulation',
    diff='Medium',
    topic='Simulation',
    spec=r"""
A robot starts at `(0, 0)` facing north. Command -2 turns left, -1 turns right, and 1 to 9 walks that many steps, stopping in front of an obstacle. Return the largest squared distance from the origin ever reached.

**Example**
```
[4,-1,3], no obstacles          → 25
[4,-1,4,-2,4], obstacle (2, 4)  → 65
```

**Constraints**
* up to `10^4` commands and obstacles; an obstacle on the origin only blocks later returns
""",
    test=r"""
static WalkingRobot solution;

TEST(examples) {
    expectEqual(25, solution.robotSim({4, -1, 3}, {}));
    expectEqual(65, solution.robotSim({4, -1, 4, -2, 4}, {{2, 4}}));
    expectEqual(36, solution.robotSim({6, -1, -1, 6}, {{0, 0}}));
}
""",
    versions=[
        dict(
            name='Sorted obstacles per line',
            idea='Store the obstacles of each row and column sorted and jump directly to the next one.',
            approach=r"""
**No single steps.** For a walk along a column, find the nearest obstacle in the direction of travel with a sorted set, and stop one cell before it. The cost does not depend on the number of steps, which matters if commands can be long.

* Time: **O((c + b) log b)** — one search per walk.
* Space: **O(b)** — the obstacles by row and by column.
""",
            code=r"""
class WalkingRobot {
public:
    int robotSim(const std::vector<int>& commands, const std::vector<std::vector<int>>& obstacles) {
        MyHashMap<int, std::set<int>> columns, rows;
        for (const std::vector<int>& o : obstacles) {
            columns[o[0]].insert(o[1]);
            rows[o[1]].insert(o[0]);
        }
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c < 0) {
                d = (d + (c == -1 ? 1 : 3)) % 4;
                continue;
            }
            if (d % 2 == 0) y = walk(columns.find(x), y, d == 0 ? c : -c);
            else x = walk(rows.find(y), x, d == 1 ? c : -c);
            best = std::max(best, x * x + y * y);
        }
        return best;
    }

private:
    int walk(const std::set<int>* line, int from, int by) {
        if (line == nullptr) return from + by;
        if (by > 0) {
            auto block = line->upper_bound(from);
            return block == line->end() ? from + by : std::min(from + by, *block - 1);
        }
        auto block = line->lower_bound(from);
        return block == line->begin() ? from + by : std::max(from + by, *std::prev(block) + 1);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(C, O) {
  const N = ['north', 'east', 'south', 'west']; let x = 0, y = 0, d = 0, b = 0; A.step('Group the obstacles by column and by row.', A.arr('obstacles', O.map(o => `(${o})`), { noIdx: true })); C.forEach((c, i) => { const v = () => [A.arr('commands', C, { hl: { [i]: 'cur' } }), A.vars({ x, y, best: b })]; if (c < 0) { d = (d + (c === -1 ? 1 : 3)) % 4; A.step(`Turn: now facing ${N[d]}.`, v()); return; } const ver = d % 2 === 0, s = d === 0 || d === 1 ? 1 : -1, p = ver ? y : x, L = O.filter(o => (ver ? o[0] === x : o[1] === y)).map(o => (ver ? o[1] : o[0])).filter(q => (q - p) * s > 0).sort((m, n) => (m - n) * s), t = L.length && Math.abs(L[0] - p) <= c ? L[0] - s : p + c * s; if (ver) y = t; else x = t; b = Math.max(b, x * x + y * y); A.step(`Walk ${c} ${N[d]}: ${L.length ? `the next obstacle in this ${ver ? 'column' : 'row'} is at ${L[0]}` : `no obstacle ahead in this ${ver ? 'column' : 'row'}`}. Now at (${x}, ${y}).`, v()); }); A.step(`Largest squared distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around an obstacle', 'obstacle at (2, 4)', () => run([4, -1, 4, -2, 4], [[2, 4]]));
""",
        ),
        dict(
            name='Set of obstacles',
            idea='Walk step by step and look up the next cell in a hash set.',
            approach=r"""
**Constant time per step.** Pack both coordinates into one `long long` key and store all obstacles. Directions are numbered clockwise, so turning is an addition modulo 4.

* Time: **O(c + b)** — `c` commands with up to 9 steps, `b` obstacles.
* Space: **O(b)** — the set.
""",
            code=r"""
class WalkingRobot {
public:
    int robotSim(const std::vector<int>& commands, const std::vector<std::vector<int>>& obstacles) {
        MyHashSet<long long> blocked;
        for (const std::vector<int>& o : obstacles) blocked.insert(key(o[0], o[1]));
        std::vector<int> dx = {0, 1, 0, -1};
        std::vector<int> dy = {1, 0, -1, 0};
        int x = 0, y = 0, d = 0, best = 0;
        for (int c : commands) {
            if (c == -1) d = (d + 1) % 4;
            else if (c == -2) d = (d + 3) % 4;
            for (; c > 0 && !blocked.contains(key(x + dx[d], y + dy[d])); --c) {
                x += dx[d];
                y += dy[d];
            }
            best = std::max(best, x * x + y * y);
        }
        return best;
    }

private:
    long long key(int x, int y) { return x * 1'000'003LL + y; }
};
""",
            trace=r"""
function run(C, O) {
  const D = [[0, 1, 'north', '↑'], [1, 0, 'east', '→'], [0, -1, 'south', '↓'], [-1, 0, 'west', '←']], W = 9; let x = 0, y = 0, d = 0, b = 0; const T = {}; const V = () => A.grid('map (start at the bottom left)', [...Array(W)].map((_, r) => [...Array(W)].map((_, c) => (c === x && W - 1 - r === y ? D[d][3] : O.some(o => o[0] === c && o[1] === W - 1 - r) ? '✕' : ''))), { hl: { ...T, [`${W - 1 - y},${x}`]: 'cur' } }); const m = () => (T[`${W - 1 - y},${x}`] = 'sel'); m(); A.step('Start at (0, 0), facing north. ✕ is an obstacle.', V(), A.arr('commands', C)); C.forEach((c, i) => { let s; if (c < 0) { d = (d + (c === -1 ? 1 : 3)) % 4; s = `Turn ${c === -1 ? 'right' : 'left'}: facing ${D[d][2]}.`; } else { let k = 0; for (; k < c && !O.some(o => o[0] === x + D[d][0] && o[1] === y + D[d][1]); k++) { x += D[d][0]; y += D[d][1]; m(); } s = k < c ? `Walk ${c}: blocked after ${k} step${k === 1 ? '' : 's'}.` : `Walk ${c} steps.`; } b = Math.max(b, x * x + y * y); A.step(s, V(), A.arr('commands', C, { hl: { [i]: 'cur' } }), A.vars({ x, y, best: b })); }); A.step(`Largest squared distance: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Around an obstacle', 'obstacle at (2, 4)', () => run([4, -1, 4, -2, 4], [[2, 4]]));
A.scenario('No obstacles', '[4,-1,3]', () => run([4, -1, 3], []));
""",
        ),
    ],
)
