"""2258. Escape the Spreading Fire"""

PROBLEM = dict(
    num=2258,
    slug='escape-the-spreading-fire',
    title='Escape the Spreading Fire',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
In the grid, 0 is grass, 1 is fire and 2 is a wall. You go from the upper left to the lower right cell, one cell per minute. After each of your moves, the fire spreads to all neighbouring grass cells. The goal may be reached in the same minute as the fire. Return the largest number of minutes you can wait before starting, `-1` if you cannot arrive, or `10^9` if you can wait forever.

**Example**
```
[[0,0,0,0],[0,1,2,0],[0,2,0,0]] → -1
[[0,0,0],[2,2,0],[1,2,0]]       → 1000000000
```

**Constraints**
* up to `2 * 10^4` cells
""",
    test=r"""
static SpreadingFire solution;

TEST(examples) {
    expectEqual(3, solution.maximumMinutes({{0, 2, 0, 0, 0, 0, 0},
                                            {0, 0, 0, 2, 2, 1, 0},
                                            {0, 2, 0, 0, 1, 2, 0},
                                            {0, 0, 2, 2, 2, 0, 2},
                                            {0, 0, 0, 0, 0, 0, 0}}));
    expectEqual(-1, solution.maximumMinutes({{0, 0, 0, 0}, {0, 1, 2, 0}, {0, 2, 0, 0}}));
    expectEqual(1000000000, solution.maximumMinutes({{0, 0, 0}, {2, 2, 0}, {1, 2, 0}}));
}
""",
    versions=[
        dict(
            name='Binary search over the waiting time',
            idea='If you can wait t minutes, you can also wait fewer; test single times.',
            approach=r"""
**Really walk.** The times of the fire are computed once. For a waiting time, a search enters a cell only if you are there before the fire; at the goal, the same minute is enough. If waiting `m · n` minutes works, the fire never comes.

* Time: **O(m · n · log(m · n))** — one search per tested time.
* Space: **O(m · n)** — times and marks.
""",
            code=r"""
class SpreadingFire {
public:
    int maximumMinutes(const std::vector<std::vector<int>>& grid) {
        int cells = std::ssize(grid) * std::ssize(grid[0]);
        std::vector<std::vector<int>> fire = fireTimes(grid);
        if (arrives(grid, fire, cells)) return 1'000'000'000;
        int lo = -1, hi = cells - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (arrives(grid, fire, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    std::vector<std::vector<int>> fireTimes(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> time(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                time[r][c] = grid[r][c] == 1 ? 0 : INT_MAX;
                if (grid[r][c] == 1) queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] != INT_MAX) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.push({r, c});
            }
        }
        return time;
    }

    bool arrives(const std::vector<std::vector<int>>& grid, const std::vector<std::vector<int>>& fire, int wait) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        seen[0][0] = true;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0, wait});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            int now = cell[2] + 1;
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || seen[r][c]) continue;
                if (r == m - 1 && c == n - 1 && now <= fire[r][c]) return true;
                if (now >= fire[r][c]) continue;
                seen[r][c] = true;
                queue.push({r, c, now});
            }
        }
        return false;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, F = G.map(r => r.map(x => (x === 1 ? 0 : Infinity))), Q = []; G.forEach((r, i) => r.forEach((x, j) => x === 1 && Q.push([i, j]))); const nb = (r, c) => [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]].filter(([a, b]) => G[a]?.[b] === 0); for (const [r, c] of Q) for (const [a, b] of nb(r, c)) if (F[a][b] === Infinity) { F[a][b] = F[r][c] + 1; Q.push([a, b]); } const go = w => { const D = { '0,0': w }, q = [[0, 0]]; let o = false; for (const [r, c] of q) for (const [a, b] of nb(r, c)) { const t = D[`${r},${c}`] + 1, g = a === m - 1 && b === n - 1; if (`${a},${b}` in D || (g ? t > F[a][b] : t >= F[a][b])) continue; D[`${a},${b}`] = t; if (g) o = true; else q.push([a, b]); } A.step(`Wait ${w} minute${w === 1 ? '' : 's'}: the goal is ${o ? 'reached' : 'not reached'}.`, A.grid('your arrival', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : D[`${i},${j}`] ?? ''))), { hl: { ...Object.fromEntries(Object.keys(D).map(k => [k, 'ok'])), ...(o ? {} : { [`${m - 1},${n - 1}`]: 'bad' }) } })); return o; }; A.step('Compute the minute in which each cell burns.', A.grid('fire', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : F[i][j] === Infinity ? '' : F[i][j]))))); if (go(m * n)) { A.step('The fire never comes.', A.text('Result', 1000000000, 'ok')); return; } let l = -1, h = m * n - 1; while (l < h) { const k = (l + h + 1) >> 1; if (go(k)) l = k; else h = k - 1; A.step(l < h ? `The answer is between ${l} and ${h}.` : 'Only one value is left.', A.vars({ lo: l, hi: h })); } A.step(l < 0 ? 'Even without waiting, you do not arrive.' : `Wait ${l} minute${l === 1 ? '' : 's'}.`, A.text('Result', l, l < 0 ? 'bad' : 'ok'));
}
A.scenario('Some time to wait', '5 × 7', () => run([[0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 1, 0], [0, 2, 0, 0, 1, 2, 0], [0, 0, 2, 2, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Too late', '3 × 4', () => run([[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]]));
""",
        ),
        dict(
            name='Compare two arrival times',
            idea='Measure once for the person and once for the fire; the difference at the goal is the time to wait.',
            approach=r"""
**Two searches.** If the fire can never reach the goal, waiting is free. If you cannot reach it, or the fire is faster, the answer is `-1`. Otherwise, `spare = fire − person` at the goal.
**Same minute.** With `spare` minutes of waiting, both arrive together. This is allowed only if the fire does not follow you on your last step: one neighbour of the goal must have a larger difference than `spare`. Otherwise, the answer is one less.

* Time: **O(m · n)** — two searches.
* Space: **O(m · n)** — two tables of times.
""",
            code=r"""
class SpreadingFire {
public:
    int maximumMinutes(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> fire = times(grid, true);
        std::vector<std::vector<int>> person = times(grid, false);
        if (person[m - 1][n - 1] < 0) return -1;
        if (fire[m - 1][n - 1] < 0) return 1'000'000'000;
        int spare = fire[m - 1][n - 1] - person[m - 1][n - 1];
        if (spare < 0) return -1;
        bool above = person[m - 2][n - 1] >= 0 && fire[m - 2][n - 1] - person[m - 2][n - 1] > spare;
        bool left = person[m - 1][n - 2] >= 0 && fire[m - 1][n - 2] - person[m - 1][n - 2] > spare;
        return above || left ? spare : spare - 1;
    }

private:
    std::vector<std::vector<int>> times(const std::vector<std::vector<int>>& grid, bool fire) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> time(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                time[r][c] = -1;
                if (fire ? grid[r][c] != 1 : r + c > 0) continue;
                time[r][c] = 0;
                queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || grid[r][c] != 0 || time[r][c] >= 0) continue;
                time[r][c] = time[cell[0]][cell[1]] + 1;
                queue.push({r, c});
            }
        }
        return time;
    }
};
""",
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length; const T = f => { const D = G.map(r => r.map(() => -1)), Q = []; G.forEach((r, i) => r.forEach((x, j) => { if (f ? x === 1 : i + j === 0) { D[i][j] = 0; Q.push([i, j]); } })); for (const [r, c] of Q) for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] === 0 && D[a][b] < 0) { D[a][b] = D[r][c] + 1; Q.push([a, b]); } return D; }; const F = T(true), P = T(false), S = (D, t, k) => A.grid(k === 'cur' ? 'you' : 'fire', G.map((r, i) => r.map((x, j) => (x === 2 ? '█' : D[i][j] >= 0 && D[i][j] <= t ? D[i][j] : ''))), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x !== 2 && D[i][j] >= 0 && D[i][j] <= t ? [[`${i},${j}`, D[i][j] === t ? k : k === 'bad' ? 'bad' : 'sel']] : [])))) }); A.step('Two searches: one for you, one for the fire.', A.grid('grid', G.map(r => r.map(x => ['·', 'F', '█'][x])))); const X = Math.max(...F.flat(), ...P.flat()); for (let t = 0; t <= X; t++) A.step(`Minute ${t}.`, S(P, t, 'cur'), S(F, t, 'bad')); const p = P[m - 1][n - 1], f = F[m - 1][n - 1], R = (x, s) => A.step(s, A.text('Result', x, x < 0 ? 'bad' : 'ok')); if (p < 0) return R(-1, 'You cannot reach the goal.'); if (f < 0) return R(1000000000, 'The fire never reaches the goal: wait as long as you like.'); const s = f - p; if (s < 0) return R(-1, `The fire needs ${f} minutes, you need ${p}: too late.`); const N = [[m - 2, n - 1], [m - 1, n - 2]].filter(([r, c]) => P[r][c] >= 0), o = N.some(([r, c]) => F[r][c] - P[r][c] > s); A.step(`At the goal: ${f} − ${p} = ${s} spare minute${s === 1 ? '' : 's'}.`, S(P, X, 'cur'), S(F, X, 'bad'), A.vars({ spare: s })); A.step(`Differences beside the goal: ${N.map(([r, c]) => F[r][c] - P[r][c]).join(' and ')}. ${o ? 'The fire comes from another side' : 'The fire follows you, so start one minute earlier'}.`, A.vars({ spare: s, answer: o ? s : s - 1 })); R(o ? s : s - 1, `${o ? s : s - 1}.`);
}
A.scenario('Some time to wait', '5 × 7', () => run([[0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 1, 0], [0, 2, 0, 0, 1, 2, 0], [0, 0, 2, 2, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Fire behind a wall', '3 × 3', () => run([[0, 0, 0], [2, 2, 0], [1, 2, 0]]));
A.scenario('Too late', '3 × 4', () => run([[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]]));
""",
        ),
    ],
)
