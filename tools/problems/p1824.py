"""1824. Minimum Sideway Jumps"""

PROBLEM = dict(
    num=1824,
    slug='minimum-sideway-jumps',
    title='Minimum Sideway Jumps',
    diff='Medium',
    topic='1D DP',
    spec=r"""
A frog starts in lane 2 of a road with three lanes and moves from point 0 to `n`. `obstacles[i]` is the lane blocked at point `i` (0 for none). It moves forward if the lane is free at the next point, and can jump to any free lane at the same point. Return the fewest side jumps.

**Example**
```
[0,1,2,3,0]   → 2
[0,1,1,3,3,0] → 0
[0,2,1,0,3,0] → 2
```

**Constraints**
* `1 <= n <= 5 * 10^5`
""",
    test=r"""
static MinSidewayJumps solution;

TEST(examples) {
    expectEqual(2, solution.minSideJumps({0, 1, 2, 3, 0}));
    expectEqual(0, solution.minSideJumps({0, 1, 1, 3, 3, 0}));
    expectEqual(2, solution.minSideJumps({0, 2, 1, 0, 3, 0}));
    expectEqual(0, solution.minSideJumps({0, 0}));
}
""",
    versions=[
        dict(
            name='Greedy: jump only when blocked',
            idea='Walk straight on until blocked, then change to the lane that stays free longest.',
            approach=r"""
**As late as possible.** Without an obstacle ahead a jump never helps. When the next point is blocked, two lanes are left. Look ahead to see which of them is blocked first, and take the other one. The look-ahead ends where the next jump may become necessary, so it is linear overall.

* Time: **O(n)** — the frog's position and the look-ahead only advance together.
* Space: **O(1)**
""",
            code=r"""
class MinSidewayJumps {
public:
    int minSideJumps(const std::vector<int>& obstacles) {
        int lane = 2, jumps = 0;
        for (int i = 0; i + 1 < std::ssize(obstacles); ++i) {
            if (obstacles[i + 1] != lane) continue;
            ++jumps;
            int k = i + 1, here = obstacles[i];
            if (here != 0) lane = 6 - lane - here;  // only one lane is free at this point
            else {
                while (k < std::ssize(obstacles) && (obstacles[k] == lane || obstacles[k] == 0)) ++k;
                lane = k == std::ssize(obstacles) ? lane % 3 + 1 : 6 - lane - obstacles[k];
            }
        }
        return jumps;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(o) {
  let l = 2, n = 0; const G = [1, 2, 3].map(q => o.map(x => (x === q ? '■' : ''))), p = { '1,0': 'cur' }; A.step('Go straight on as long as possible.', A.grid('road (lanes 1 to 3)', G, { hl: p })); for (let i = 0; i + 1 < o.length; i++) { if (o[i + 1] === l) { n++; let s; if (o[i]) { const q = 6 - l - o[i]; s = `lane ${o[i]} is blocked here, so only lane ${q} is possible`; l = q; } else { let k = i + 1; while (k < o.length && (o[k] === l || !o[k])) k++; const q = k === o.length ? l % 3 + 1 : 6 - l - o[k]; s = k === o.length ? `both other lanes stay free: take lane ${q}` : `lane ${o[k]} is blocked first, at ${k}: take lane ${q}`; l = q; } p[`${l - 1},${i}`] = 'ok'; A.step(`Blocked at point ${i + 1}: ${s}.`, A.grid('road (lanes 1 to 3)', G, { hl: p }), A.vars({ jumps: n })); } p[`${l - 1},${i + 1}`] = 'cur'; A.step(`Move to point ${i + 1} in lane ${l}.`, A.grid('road (lanes 1 to 3)', G, { hl: p }), A.vars({ jumps: n })); } A.step(`${n} side jumps.`, A.text('Result', n, 'ok'));
}
A.scenario('Obstacles in every lane', '[0,1,2,3,0]', () => run([0, 1, 2, 3, 0]));
A.scenario('Look ahead', '[0,2,1,0,3,0]', () => run([0, 2, 1, 0, 3, 0]));
""",
        ),
        dict(
            name='Three running costs',
            idea='Track the fewest side jumps needed to stand in each of the three lanes at every point.',
            approach=r"""
**Dynamic programming with three values.** At each point the blocked lane costs infinity. Going straight keeps the cost of a lane. Every free lane can also be reached by one jump from the cheapest free lane at this point.

* Time: **O(n)** — constant work per point.
* Space: **O(1)** — three values.
""",
            code=r"""
class MinSidewayJumps {
public:
    int minSideJumps(const std::vector<int>& obstacles) {
        int blocked = 1'000'000;
        std::vector<int> cost = {1, 0, 1};
        for (int o : obstacles) {
            if (o > 0) cost[o - 1] = blocked;
            int jump = std::min(cost[0], std::min(cost[1], cost[2])) + 1;
            for (int lane = 0; lane < 3; ++lane)
                if (lane != o - 1) cost[lane] = std::min(cost[lane], jump);
        }
        return std::min(cost[0], std::min(cost[1], cost[2]));
    }
};
""",
            trace=r"""
function run(o) {
  let c = [1, 0, 1]; const G = [1, 2, 3].map(l => o.map(x => (x === l ? '■' : ''))), D = [0, 1, 2].map(() => o.map(() => '')); A.step('The frog starts in lane 2. ■ marks an obstacle.', A.grid('road (lanes 1 to 3)', G, { hl: { '1,0': 'cur' } })); o.forEach((x, i) => { if (x) c[x - 1] = Infinity; const j = Math.min(...c) + 1; c = c.map((v, l) => (l === x - 1 ? v : Math.min(v, j))); c.forEach((v, l) => (D[l][i] = v === Infinity ? '■' : v)); A.step(`Point ${i}: ${x ? `lane ${x} is blocked. ` : ''}Cheapest lane costs ${j - 1}; any other free lane at most ${j}.`, A.grid('fewest side jumps', D, { hl: Object.fromEntries([0, 1, 2].map(l => [`${l},${i}`, c[l] === Infinity ? 'bad' : c[l] === j - 1 ? 'ok' : 'cur'])) })); }); A.step(`Fewest side jumps: ${Math.min(...c)}.`, A.text('Result', Math.min(...c), 'ok'));
}
A.scenario('Obstacles in every lane', '[0,1,2,3,0]', () => run([0, 1, 2, 3, 0]));
A.scenario('Lane 2 stays free', '[0,1,1,3,3,0]', () => run([0, 1, 1, 3, 3, 0]));
""",
        ),
    ],
)
