"""174. Dungeon Game"""

PROBLEM = dict(
    num=174,
    slug='dungeon-game',
    title='Dungeon Game',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
A knight walks from the top-left to the bottom-right room, only right or down. Each room changes his health by `dungeon[r][c]`. His health must always stay at 1 or more. Return the smallest starting health that is enough.

**Example**
```
[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7
[[0]]                             → 1
```

**Constraints**
* `1 <= m, n <= 200`, `-1000 <= dungeon[r][c] <= 1000`
""",
    test=r"""
static DungeonGame solution;

TEST(examples) {
    expectEqual(7, solution.calculateMinimumHP({{-2, -3, 3}, {-5, -10, 1}, {10, 30, -5}}));
    expectEqual(1, solution.calculateMinimumHP({{0}}));
    expectEqual(1, solution.calculateMinimumHP({{100}}));
    expectEqual(4, solution.calculateMinimumHP({{-1, -2}}));
}
""",
    versions=[
        dict(
            name='Binary search the starting health',
            idea='Guess a starting health and check with a forward pass whether some path survives.',
            approach=r"""
**Check a guess.** With a fixed start, the most health possible in each room can be computed forwards; a room is dead if that is below 1. More starting health never hurts, so binary search finds the smallest that works.

* Time: **O(m · n · log V)** — `V` is the largest possible need, about 400,000.
* Space: **O(n)** — one row per check.
""",
            code=r"""
class DungeonGame {
public:
    int calculateMinimumHP(const std::vector<std::vector<int>>& dungeon) {
        int lo = 1, hi = 1000 * (std::ssize(dungeon) + std::ssize(dungeon[0])) + 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (survives(dungeon, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool survives(const std::vector<std::vector<int>>& d, int start) {
        int n = std::ssize(d[0]);
        std::vector<int> health(n);  // 0 means no living path
        for (int r = 0; r < std::ssize(d); ++r) {
            for (int c = 0; c < n; ++c) {
                int before = r == 0 && c == 0 ? start : std::max(health[c], c > 0 ? health[c - 1] : 0);
                health[c] = before > 0 ? std::max(0, before + d[r][c]) : 0;
            }
        }
        return health[n - 1] > 0;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(g, hi) {
  let lo = 1; A.step(`Search the starting health between 1 and ${hi}.`, A.grid('dungeon', g));
  while (lo < hi) { const s = (lo + hi) >> 1, h = g.map(r => r.map(() => 0)); g.forEach((r, i) => r.forEach((x, j) => { const b = i + j ? Math.max(h[i - 1]?.[j] || 0, h[i][j - 1] || 0) : s; h[i][j] = b > 0 ? Math.max(0, b + x) : 0; })); const ok = h.at(-1).at(-1) > 0; A.step(`Start with ${s}: ${ok ? `arrive with ${h.at(-1).at(-1)}. Try less.` : 'nobody arrives alive. More is needed.'}`, A.grid('best health in each room (0 = dead)', h, { hl: Object.fromEntries(h.flatMap((r, i) => r.map((x, j) => [`${i},${j}`, x ? 'ok' : 'bad']))) }), A.vars({ low: lo, high: hi })); if (ok) hi = s; else lo = s + 1; }
  A.step(`Smallest starting health: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]], 16));
""",
        ),
        dict(
            name='DP from the end',
            idea='Ask how much health is needed on entering a room, working backwards from the princess.',
            approach=r"""
**Backwards.** Going forwards, both the sum and the lowest point matter. Backwards one number is enough: `need` in a room is the smaller need of the two next rooms minus the room's value, but at least 1. A single row is enough to store it.

* Time: **O(m · n)** — each room once.
* Space: **O(n)** — one row.
""",
            code=r"""
class DungeonGame {
public:
    int calculateMinimumHP(const std::vector<std::vector<int>>& dungeon) {
        int n = std::ssize(dungeon[0]);
        std::vector<int> need(n + 1, INT_MAX);
        need[n - 1] = 1;
        for (int r = std::ssize(dungeon) - 1; r >= 0; --r)
            for (int c = n - 1; c >= 0; --c) need[c] = std::max(1, std::min(need[c], need[c + 1]) - dungeon[r][c]);
        return need[0];
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, d = g.map(r => r.map(() => '')); A.step('Start at the last room: after it, at least 1 health must be left.', A.grid('dungeon', g), A.grid('health needed on entering', d));
  for (let r = m - 1; r >= 0; r--) for (let c = n - 1; c >= 0; c--) { const x = d[r + 1]?.[c] ?? Infinity, y = d[r]?.[c + 1] ?? Infinity, b = r === m - 1 && c === n - 1 ? 1 : Math.min(x, y); d[r][c] = Math.max(1, b - g[r][c]); A.step(`Room (${r}, ${c}): afterwards ${b} is needed, and the room gives ${g[r][c]}: ${b} − (${g[r][c]}) = ${b - g[r][c]}${b - g[r][c] < 1 ? ', but at least 1' : ''}.`, A.grid('dungeon', g, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('health needed on entering', d, { hl: { [`${r},${c}`]: 'ok', ...(b === 1 && r === m - 1 && c === n - 1 ? {} : x <= y ? { [`${r + 1},${c}`]: 'sel' } : { [`${r},${c + 1}`]: 'sel' }) } })); }
  A.step(`Starting health: ${d[0][0]}.`, A.text('Result', d[0][0], 'ok'));
}
A.scenario('LeetCode example', '3 × 3', () => run([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]));
A.scenario('Two ways', '2 × 2', () => run([[-1, -4], [-2, 3]]));
""",
        ),
    ],
)
