"""1926. Nearest Exit from Entrance in Maze"""

PROBLEM = dict(
    num=1926,
    slug='nearest-exit-from-entrance-in-maze',
    title='Nearest Exit from Entrance in Maze',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
In a maze of `'.'` (empty) and `'+'` (wall), starting at `entrance`, return the number of steps to the nearest **exit**: an empty cell on the
border that is not the entrance. Return `-1` if none is reachable.

**Example**
```
maze = [["+","+",".","+"],[".",".",".","+"],["+","+","+","."]], entrance = [1,2] → 1
maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]             → 2
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static NearestExit solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(examples) {
    expectEqual(1, solution.nearestExit(m({"++.+", "...+", "+++."}), {1, 2}));
    expectEqual(2, solution.nearestExit(m({"+++", "...", "+++"}), {1, 0}));
    expectEqual(-1, solution.nearestExit(m({".+"}), {0, 0}));
}
""",
    versions=[
        dict(
            name='Search from all exits',
            idea='Begin at every exit at the same time and stop at the entrance.',
            approach=r"""
**Multi-source BFS.** All free cells on the border except the entrance have distance 0. The search spreads in rings; when it reaches the entrance, the distance of the nearest exit is known. This direction is useful if there are many questions for the same maze.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — distances and queue.
""",
            code=r"""
class NearestExit {
public:
    int nearestExit(const std::vector<std::string>& maze, const std::vector<int>& entrance) {
        int m = std::ssize(maze), n = std::ssize(maze[0]), goal = entrance[0] * n + entrance[1];
        std::vector<int> distance(m * n, -1);
        std::queue<int> queue;
        for (int i = 0; i < m * n; ++i) {
            int r = i / n, c = i % n;
            bool border = r == 0 || c == 0 || r == m - 1 || c == n - 1;
            if (!border || maze[r][c] == '+' || i == goal) continue;
            distance[i] = 0;
            queue.push(i);
        }
        while (!queue.empty()) {
            int cell = queue.front();
            queue.pop();
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || maze[r][c] == '+' || distance[r * n + c] >= 0) continue;
                distance[r * n + c] = distance[cell] + 1;
                queue.push(r * n + c);
            }
        }
        return distance[goal];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M, [a, b]) {
  M = M.map(r => [...r]); const m = M.length, n = M[0].length, D = M.map(r => r.map(x => (x === '+' ? '+' : ''))), Q = []; M.forEach((q, r) => q.forEach((x, c) => { if (x === '.' && (!r || !c || r === m - 1 || c === n - 1) && !(r === a && c === b)) { D[r][c] = 0; Q.push([r, c]); } })); const E = { [`${a},${b}`]: 'alt' }; A.step('The entrance.', A.grid('maze', M, { hl: E })); A.step(`${Q.length} exit${Q.length === 1 ? ' has' : 's have'} the distance 0.`, A.grid('distance', D, { hl: { ...E, ...Object.fromEntries(Q.map(k => [k.join(','), 'ok'])) } })); while (Q.length) { const [r, c] = Q.shift(), N = []; for (const [x, y] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (D[x]?.[y] === '') { D[x][y] = D[r][c] + 1; Q.push([x, y]); N.push(`${x},${y}`); } if (N.length) A.step(`From (${r}, ${c}): ${N.length} cell${N.length > 1 ? 's' : ''} with distance ${D[r][c] + 1}.`, A.grid('distance', D, { hl: { ...E, [`${r},${c}`]: 'cur', ...Object.fromEntries(N.map(k => [k, 'ok'])) } })); } const v = D[a][b] === '' ? -1 : D[a][b]; A.step(v < 0 ? 'The entrance is never reached.' : `The entrance has the distance ${v}.`, A.text('Result', v, v < 0 ? 'bad' : 'ok'));
}
A.scenario('Several exits', '3 × 5 maze', () => run(['++.++', '+....', '+++++'], [1, 1]));
A.scenario('Corridor', '3 × 3 maze', () => run(['+++', '...', '+++'], [1, 0]));
A.scenario('No exit', '3 × 3 maze', () => run(['+++', '+..', '+++'], [1, 2]));
""",
        ),
        dict(
            name='BFS from the entrance',
            idea='BFS from the entrance; the first empty border cell reached (other than the entrance) is the nearest exit.',
            approach=r"""
**Level-order BFS.** Mark cells as visited when enqueued. Each level is one step; the first border cell dequeued (excluding the start)
is the answer.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the queue and marks.
""",
            code=r"""
class NearestExit {
public:
    int nearestExit(const std::vector<std::string>& maze, const std::vector<int>& entrance) {
        int m = std::ssize(maze), n = std::ssize(maze[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::queue<std::vector<int>> queue;
        queue.push(entrance);
        seen[entrance[0]][entrance[1]] = true;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int steps = 0; !queue.empty(); ++steps) {
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> c = std::move(queue.front());
                queue.pop();
                bool border = c[0] == 0 || c[1] == 0 || c[0] == m - 1 || c[1] == n - 1;
                if (border && steps > 0) return steps;
                for (const std::vector<int>& d : dirs) {
                    int r = c[0] + d[0], k = c[1] + d[1];
                    if (r >= 0 && r < m && k >= 0 && k < n && maze[r][k] == '.' && !seen[r][k]) {
                        seen[r][k] = true;
                        queue.push({r, k});
                    }
                }
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(rows, ent) {
  const g = rows.map(r => [...r]), m = g.length, n = g[0].length, seen = new Set([ent.join()]); let q = [ent];
  const view = (msg, extra = {}) => A.step(msg, A.grid('maze', g.map(r => r.map(c => (c === '+' ? '' : ''))), { hl: { ...Object.fromEntries(g.flatMap((r, i) => r.map((c, j) => [`${i},${j}`, c === '+' ? 'bar' : seen.has(`${i},${j}`) ? 'sel' : '']))), [`${ent[0]},${ent[1]}`]: 'alt', ...extra } }));
  view('Grey cells are walls; purple is the entrance. Search outward one step at a time.');
  for (let s = 0; q.length; s++) {
    const exit = q.find(([r, c]) => s > 0 && (r === 0 || c === 0 || r === m - 1 || c === n - 1));
    if (exit) { view(`After ${s} step${s > 1 ? 's' : ''}, (${exit}) is on the border: the nearest exit.`, { [`${exit[0]},${exit[1]}`]: 'ok' }); A.step('Done.', A.text('Result', s, 'ok')); return; }
    const nq = [];
    for (const [r, c] of q) for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc, k = `${a},${b}`; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === '.' && !seen.has(k)) { seen.add(k); nq.push([a, b]); } }
    q = nq;
    view(`Step ${s + 1}: the frontier reaches ${nq.length} new cell${nq.length === 1 ? '' : 's'}.`, Object.fromEntries(nq.map(([a, b]) => [`${a},${b}`, 'cur'])));
  }
  A.step('No exit is reachable.', A.text('Result', -1, 'bad'));
}
A.scenario('Corridor', 'maze = ["+++","...","+++"], entrance = [1,0]', () => run(['+++', '...', '+++'], [1, 0]));
""",
        ),
    ],
)
