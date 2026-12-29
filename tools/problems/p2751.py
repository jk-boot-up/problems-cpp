"""2751. Robot Collisions"""

PROBLEM = dict(
    num=2751,
    slug='robot-collisions',
    title='Robot Collisions',
    diff='Hard',
    topic='Stack',
    spec=r"""
Robots stand at different positions with a health value and a direction `L` or `R`; all move at the same speed. When two meet, the weaker one is removed and the other loses 1 health; equally strong ones are both removed. Return the health of the survivors in the original order.

**Example**
```
positions = [3,5,2,6], healths = [10,10,15,12], directions = "RLRL"  → [14]
positions = [1,2,5,6], healths = [10,10,11,11], directions = "RLRL" → []
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static RobotCollisions solution;

TEST(examples) {
    expectEqual({2, 17, 9, 15, 10}, solution.survivedRobotsHealths({5, 4, 3, 2, 1}, {2, 17, 9, 15, 10}, "RRRRR"));
    expectEqual({14}, solution.survivedRobotsHealths({3, 5, 2, 6}, {10, 10, 15, 12}, "RLRL"));
    expectEqual({}, solution.survivedRobotsHealths({1, 2, 5, 6}, {10, 10, 11, 11}, "RLRL"));
    expectEqual({3}, solution.survivedRobotsHealths({1, 2, 3}, {1, 2, 5}, "RRL"));
}
""",
    versions=[
        dict(
            name='Resolve neighbours again and again',
            idea='Search the line for a robot moving right next to one moving left and let them fight.',
            approach=r"""
**Simulation without a stack.** The order in which independent pairs fight does not change the result. After each fight, start searching from the beginning.

* Time: **O(n²)** — up to `n` fights with a search each.
* Space: **O(n)** — the list of robots.
""",
            code=r"""
class RobotCollisions {
public:
    std::vector<int> survivedRobotsHealths(const std::vector<int>& positions, const std::vector<int>& healths,
                                           const std::string& directions) {
        std::vector<int> line;
        for (int i = 0; i < std::ssize(positions); ++i) line.push_back(i);
        std::stable_sort(line.begin(), line.end(), [&](int a, int b) { return positions[a] < positions[b]; });
        std::vector<int> health = healths;
        for (int k = 0; k + 1 < std::ssize(line);) {
            int a = line[k], b = line[k + 1];
            if (directions[a] != 'R' || directions[b] != 'L') {
                ++k;
                continue;
            }
            if (health[a] == health[b]) {
                line.erase(line.begin() + k + 1);
                line.erase(line.begin() + k);
            } else {
                int winner = health[a] > health[b] ? a : b;
                --health[winner];
                line.erase(line.begin() + (winner == a ? k + 1 : k));
            }
            k = 0;
        }
        std::sort(line.begin(), line.end());
        std::vector<int> out;
        for (int i : line) out.push_back(health[i]);
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, H, D) {
  const l = P.map((_, i) => i).sort((a, b) => P[a] - P[b]), h = H.slice(); const V = x => A.arr('line', l.map(i => `${D[i] === 'R' ? '→' : '←'} ${h[i]}`), { noIdx: true, hl: x }); A.step('Sort the robots by position.', V({})); for (;;) { const k = l.findIndex((i, q) => q + 1 < l.length && D[i] === 'R' && D[l[q + 1]] === 'L'); if (k < 0) break; const a = l[k], b = l[k + 1]; A.step(`${h[a]} and ${h[b]} move towards each other.`, V({ [k]: 'cur', [k + 1]: 'cur' })); if (h[a] === h[b]) { l.splice(k, 2); A.step('Equally strong: both are removed.', V({})); } else { const w = h[a] > h[b] ? a : b; h[w]--; l.splice(w === a ? k + 1 : k, 1); A.step(`The stronger one goes on with ${h[w]}.`, V({ [k]: 'ok' })); } } A.step('No two robots will meet any more.', A.arr('Result', l.sort((a, b) => a - b).map(i => h[i]), { noIdx: true }));
}
A.scenario('Several fights', '5 robots', () => run([1, 2, 3, 4, 5], [9, 3, 4, 7, 5], 'RRRLL'));
""",
        ),
        dict(
            name='Stack of robots moving right',
            idea='In the order of positions, a robot moving left only meets the robots moving right before it.',
            approach=r"""
**Like matching brackets.** Sort the robots by position. A robot moving right goes on the stack. A robot moving left fights with the top of the stack, the nearest one coming towards it, until it is removed or the stack is empty. The start positions decide only the order.

* Time: **O(n log n)** — sorting; each fight removes a robot.
* Space: **O(n)** — order, stack and health values.
""",
            code=r"""
class RobotCollisions {
public:
    std::vector<int> survivedRobotsHealths(const std::vector<int>& positions, const std::vector<int>& healths,
                                           const std::string& directions) {
        int n = std::ssize(positions);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return positions[a] < positions[b]; });
        std::vector<int> health = healths;
        std::stack<int> right;
        for (int i : order) {
            if (directions[i] == 'R') {
                right.push(i);
                continue;
            }
            while (health[i] > 0 && !right.empty()) {
                int j = right.top(), a = health[i], b = health[j];
                health[i] = a > b ? a - 1 : 0;
                health[j] = b > a ? b - 1 : 0;
                if (health[j] == 0) right.pop();
            }
        }
        std::vector<int> out;
        for (int h : health)
            if (h > 0) out.push_back(h);
        return out;
    }
};
""",
            trace=r"""
function run(P, H, D) {
  const o = P.map((_, i) => i).sort((a, b) => P[a] - P[b]), h = H.slice(), s = []; const V = x => [A.arr('robots by position', o.map(i => (h[i] > 0 ? `${D[i] === 'R' ? '→' : '←'} ${h[i]}` : '✕')), { noIdx: true, hl: Object.fromEntries(Object.entries(x).map(([i, c]) => [o.indexOf(+i), c])) }), A.stack('moving right (health)', s.map(i => h[i]))]; A.step('Sort the robots by position. The numbers are the health values.', V({})); for (const i of o) { if (D[i] === 'R') { s.push(i); A.step(`The robot with health ${h[i]} moves right: push it.`, V({ [i]: 'cur' })); continue; } if (!s.length) { A.step(`The robot with health ${h[i]} moves left and meets nobody.`, V({ [i]: 'ok' })); continue; } while (h[i] > 0 && s.length) { const j = s.at(-1), a = h[i], b = h[j]; h[i] = a > b ? a - 1 : 0; h[j] = b > a ? b - 1 : 0; if (!h[j]) s.pop(); A.step(a === b ? `${b} meets ${a}: both are removed.` : `${b} meets ${a}: ${Math.max(a, b)} wins and drops to ${Math.max(a, b) - 1}.`, V({ [i]: h[i] ? 'ok' : 'bad', [j]: h[j] ? 'ok' : 'bad' })); } } A.step('The survivors in the original order.', A.arr('Result', h.filter(x => x > 0), { noIdx: true }));
}
A.scenario('One survivor', '4 robots', () => run([3, 5, 2, 6], [10, 10, 15, 12], 'RLRL'));
A.scenario('Several fights', '5 robots', () => run([1, 2, 3, 4, 5], [9, 3, 4, 7, 5], 'RRRLL'));
""",
        ),
    ],
)
