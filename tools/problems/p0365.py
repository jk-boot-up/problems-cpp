"""365. Water and Jug Problem"""

PROBLEM = dict(
    num=365,
    slug='water-and-jug-problem',
    title='Water and Jug Problem',
    diff='Medium',
    topic='Math',
    spec=r"""
There are two jugs with `x` and `y` litres and unlimited water. You may fill a jug, empty it, or pour one into the other until it is full or the first is empty. Return whether both jugs together can hold exactly `target` litres.

**Example**
```
x = 3, y = 5, target = 4 → true
x = 2, y = 6, target = 5 → false
x = 1, y = 2, target = 3 → true
```

**Constraints**
* `1 <= x, y, target <= 10^3`
""",
    test=r"""
static WaterAndJug solution;

TEST(examples) {
    expectTrue(solution.canMeasureWater(3, 5, 4));
    expectFalse(solution.canMeasureWater(2, 6, 5));
    expectTrue(solution.canMeasureWater(1, 2, 3));
    expectFalse(solution.canMeasureWater(1, 2, 4));
}
""",
    versions=[
        dict(
            name='Search all states',
            idea='Run a breadth-first search over the contents of both jugs.',
            approach=r"""
**State graph.** A state is the pair of amounts. From each there are six moves: fill, empty or pour, for both jugs. Stop when the sum equals the target.

* Time: **O(x · y)** — each state is visited at most once.
* Space: **O(x · y)** — the visited states.
""",
            code=r"""
class WaterAndJug {
public:
    bool canMeasureWater(int x, int y, int target) {
        std::vector<std::vector<bool>> seen(x + 1, std::vector<bool>(y + 1));
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        seen[0][0] = true;
        while (!queue.empty()) {
            std::vector<int> s = std::move(queue.front());
            queue.pop();
            int a = s[0], b = s[1];
            if (a + b == target) return true;
            int right = std::min(a, y - b), left = std::min(b, x - a);
            std::vector<std::vector<int>> next = {
                {x, b}, {a, y}, {0, b}, {a, 0}, {a - right, b + right}, {a + left, b - left}};
            for (const std::vector<int>& t : next) {
                if (seen[t[0]][t[1]]) continue;
                seen[t[0]][t[1]] = true;
                queue.push(t);
            }
        }
        return false;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(x, y, t) {
  const S = [...Array(x + 1)].map(() => new Array(y + 1).fill('')); S[0][0] = '·'; const Q = [[0, 0, ['(0, 0)']]]; A.step('Row: litres in jug x, column: litres in jug y.', A.grid('visited states', S, { hl: { '0,0': 'cur' } })); while (Q.length) { const [a, b, p] = Q.shift(); if (a + b === t) { A.step(`${a} + ${b} = ${t}: reached by ${p.join(' → ')}.`, A.grid('visited states', S, { hl: { [`${a},${b}`]: 'ok' } }), A.text('Result', true, 'ok')); return; } const r = Math.min(a, y - b), l = Math.min(b, x - a), n = []; for (const [c, d] of [[x, b], [a, y], [0, b], [a, 0], [a - r, b + r], [a + l, b - l]]) if (!S[c][d]) { S[c][d] = '·'; Q.push([c, d, [...p, `(${c}, ${d})`]]); n.push(`(${c}, ${d})`); } A.step(`From (${a}, ${b}): ${n.length ? `new states ${n.join(', ')}` : 'nothing new'}.`, A.grid('visited states', S, { hl: { [`${a},${b}`]: 'cur' } })); } A.step('All states are visited, none has the wanted sum.', A.text('Result', false, 'bad'));
}
A.scenario('Reachable amount', 'x = 3, y = 5, target = 4', () => run(3, 5, 4));
A.scenario('Only even amounts', 'x = 2, y = 6, target = 5', () => run(2, 6, 5));
""",
        ),
        dict(
            name='Greatest common divisor',
            idea='Exactly the multiples of gcd(x, y) up to x + y can be measured.',
            approach=r"""
**Bézout's identity.** Every step changes the total amount by a whole jug, so it is always `a·x + b·y`, a multiple of the greatest common divisor. Conversely, each multiple up to `x + y` can be reached. Euclid's algorithm computes the divisor.

* Time: **O(log(x + y))** — Euclid's algorithm.
* Space: **O(1)**
""",
            code=r"""
class WaterAndJug {
public:
    bool canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        int a = x, b = y;
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return target % a == 0;
    }
};
""",
            trace=r"""
function run(x, y, t) {
  A.step(`Jugs with ${x} and ${y} litres. Wanted: ${t}.`, A.vars({ x, y, target: t })); if (t > x + y) { A.step(`${t} is more than both jugs hold together (${x + y}).`, A.vars({ target: t, 'x + y': x + y })); } let a = x, b = y; while (b) { A.step(`${a} mod ${b} = ${a % b}.`, A.vars({ a, b })); [a, b] = [b, a % b]; } A.step(`The greatest common divisor is ${a}: only multiples of ${a} are possible.`, A.arr('possible amounts', [...Array(Math.floor((x + y) / a) + 1).keys()].map(i => i * a), { noIdx: true })); const o = t <= x + y && t % a === 0; A.step(`${t} is ${o ? '' : 'not '}among them.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Any amount works', 'x = 3, y = 5, target = 4', () => run(3, 5, 4));
A.scenario('Only even amounts', 'x = 2, y = 6, target = 5', () => run(2, 6, 5));
""",
        ),
    ],
)
