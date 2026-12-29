"""1642. Furthest Building You Can Reach"""

PROBLEM = dict(
    num=1642,
    slug='furthest-building-you-can-reach',
    title='Furthest Building You Can Reach',
    diff='Medium',
    topic='Heap',
    spec=r"""
Going from building `i` to a taller building `i + 1` takes either one ladder or as many bricks as the height difference. Going down or level is free. Return the furthest building index you can reach from building 0.

**Example**
```
heights = [4,2,7,6,9,14,12], bricks = 5, ladders = 1              → 4
heights = [4,12,2,7,3,18,20,3,19], bricks = 10, ladders = 2       → 7
heights = [14,3,19,3], bricks = 17, ladders = 0                   → 3
```

**Constraints**
* `1 <= heights.length <= 10^5`
""",
    test=r"""
static FurthestBuilding solution;

TEST(examples) {
    expectEqual(4, solution.furthestBuilding({4, 2, 7, 6, 9, 14, 12}, 5, 1));
    expectEqual(7, solution.furthestBuilding({4, 12, 2, 7, 3, 18, 20, 3, 19}, 10, 2));
    expectEqual(3, solution.furthestBuilding({14, 3, 19, 3}, 17, 0));
    expectEqual(0, solution.furthestBuilding({5}, 0, 0));
}
""",
    versions=[
        dict(
            name='Binary search on the distance',
            idea='For a target building, sort the climbs on the way and check whether bricks cover all but the largest.',
            approach=r"""
**Check a target.** Reaching building `x` is possible if the climbs up to it, without the `L` largest, sum to at most `bricks`. If `x` is reachable, so is everything before it, so binary search works.

* Time: **O(n log² n)** — a sort per probe.
* Space: **O(n)** — the climbs.
""",
            code=r"""
class FurthestBuilding {
public:
    int furthestBuilding(const std::vector<int>& heights, int bricks, int ladders) {
        int lo = 0, hi = std::ssize(heights) - 1;
        while (lo < hi) {
            int mid = static_cast<int>(static_cast<unsigned>(lo + hi + 1) >> 1);
            if (reachable(heights, mid, bricks, ladders)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

private:
    bool reachable(const std::vector<int>& h, int target, int bricks, int ladders) {
        std::vector<int> climbs(target);
        for (int i = 0; i < target; ++i) climbs[i] = std::max(0, h[i + 1] - h[i]);
        std::sort(climbs.begin(), climbs.end());
        long long need = 0;
        for (int i = 0; i < target - ladders; ++i) need += climbs[i];
        return need <= bricks;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(h, b, l) {
  let lo = 0, hi = h.length - 1; A.step('Binary search for the furthest reachable building.', A.arr('heights', h, { range: [lo, hi] }));
  while (lo < hi) { const m = (lo + hi + 1) >> 1, c = h.slice(1, m + 1).map((x, i) => Math.max(0, x - h[i])).sort((x, y) => x - y), need = c.slice(0, Math.max(0, m - l)).reduce((x, y) => x + y, 0), ok = need <= b; A.step(`Building ${m}: without the ${l} largest climb${l === 1 ? '' : 's'}, ${need} bricks are needed, ${b} available: ${ok ? 'reachable' : 'too far'}.`, A.arr('heights', h, { range: [lo, hi], hl: { [m]: ok ? 'ok' : 'bad' } }), A.arr('sorted climbs', c, { hl: Object.fromEntries(c.map((_, i) => [i, i >= m - l ? 'alt' : ''])) })); if (ok) lo = m; else hi = m - 1; }
  A.step(`Furthest building: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Two ladders', 'bricks = 10, ladders = 2', () => run([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2));
""",
        ),
        dict(
            name='Ladders for the largest climbs',
            idea='Use ladders first; when they run out, turn the smallest ladder climb into bricks.',
            approach=r"""
**Change your mind later.** A min-heap holds the climbs that currently use ladders. Add every climb; once there are more climbs than ladders, take out the smallest and pay for it with bricks. So the ladders always cover the largest
climbs so far. When the bricks go negative, the walk ends.

* Time: **O(n log L)** — `L` ladders in the heap.
* Space: **O(L)** — the heap.
""",
            code=r"""
class FurthestBuilding {
public:
    int furthestBuilding(const std::vector<int>& heights, int bricks, int ladders) {
        std::priority_queue<int, std::vector<int>, std::greater<>> onLadders;
        for (int i = 0; i + 1 < std::ssize(heights); ++i) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            onLadders.push(climb);
            if (std::ssize(onLadders) > ladders) {
                bricks -= onLadders.top();
                onLadders.pop();
            }
            if (bricks < 0) return i;
        }
        return std::ssize(heights) - 1;
    }
};
""",
            trace=r"""
function run(h, b, l) {
  const H = []; A.step(`${b} bricks and ${l} ladder${l === 1 ? '' : 's'}.`, A.arr('heights', h));
  for (let i = 0; i + 1 < h.length; i++) { const c = h[i + 1] - h[i]; const V = cl => [A.arr('heights', h, { hl: { [i]: 'sel', [i + 1]: cl } }), A.arr('climbs on ladders', H, { noIdx: true }), A.vars({ bricks: b })]; if (c <= 0) { A.step(`${h[i]} → ${h[i + 1]} is free.`, V('ok')); continue; } H.push(c); H.sort((x, y) => x - y); let say = 'use a ladder'; if (H.length > l) { const s = H.shift(); b -= s; say = `out of ladders, so the smallest climb, ${s}, is paid with bricks`; } if (b < 0) { A.step(`Climb ${c}: ${say}, but there are not enough.`, V('bad')); A.step(`Furthest building: ${i}.`, A.text('Result', i, 'ok')); return; } A.step(`Climb ${c}: ${say}.`, V('cur')); }
  A.step('The last building is reached.', A.text('Result', h.length - 1, 'ok'));
}
A.scenario('One ladder', 'bricks = 5, ladders = 1', () => run([4, 2, 7, 6, 9, 14, 12], 5, 1));
A.scenario('Two ladders', 'bricks = 10, ladders = 2', () => run([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2));
""",
        ),
    ],
)
