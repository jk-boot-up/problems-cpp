"""218. The Skyline Problem"""

PROBLEM = dict(
    num=218,
    slug='the-skyline-problem',
    title='The Skyline Problem',
    diff='Hard',
    topic='Heap',
    spec=r"""
Each building is `[left, right, height]`, sorted by `left`. Return the **skyline**: the key points `[x, height]` where the outline's height
changes, sorted by `x`. The last point always has height 0. No two consecutive points may have the same height.

**Example**
```
[[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]]
  → [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
[[0,2,3],[2,5,3]] → [[0,3],[5,0]]
```

**Constraints**
* `1 <= buildings.length <= 10^4`, `0 <= left < right <= 2^31 - 1`, `1 <= height <= 2^31 - 1`
""",
    test=r"""
static Skyline solution;

TEST(examples) {
    expectEqual({{2, 10}, {3, 15}, {7, 12}, {12, 0}, {15, 10}, {20, 8}, {24, 0}},
                solution.getSkyline({{2, 9, 10}, {3, 7, 15}, {5, 12, 12}, {15, 20, 10}, {19, 24, 8}}));
    expectEqual({{0, 3}, {5, 0}}, solution.getSkyline({{0, 2, 3}, {2, 5, 3}}));
}

TEST(nested) {
    expectEqual({{1, 5}, {10, 0}}, solution.getSkyline({{1, 10, 5}, {2, 3, 4}}));
    expectEqual({{1, 3}, {2, 0}}, solution.getSkyline({{1, 2, 1}, {1, 2, 2}, {1, 2, 3}}));
}
""",
    versions=[
        dict(
            name='Height at every edge',
            idea='For each edge x, scan all buildings to find the tallest one covering x.',
            approach=r"""
**Brute force.** The height just right of `x` is the tallest building with `left <= x < right`. Compute it for every distinct edge by
scanning all buildings, and keep the points where it changes.

* Time: **O(n²)** — `2n` edges, each scanning `n` buildings.
* Space: **O(n)** — the edge list.
""",
            code=r"""
class Skyline {
public:
    std::vector<std::vector<int>> getSkyline(const std::vector<std::vector<int>>& buildings) {
        std::vector<int> xs(2 * buildings.size());
        for (int i = 0; i < std::ssize(buildings); ++i) {
            xs[2 * i] = buildings[i][0];
            xs[2 * i + 1] = buildings[i][1];
        }
        std::sort(xs.begin(), xs.end());
        std::vector<std::vector<int>> out;
        for (int k = 0; k < std::ssize(xs); ++k) {
            int x = xs[k];
            if (k > 0 && x == xs[k - 1]) continue;
            int h = 0;
            for (const std::vector<int>& b : buildings)
                if (b[0] <= x && x < b[1]) h = std::max(h, b[2]);
            if (out.empty() || out.back()[1] != h) out.push_back({x, h});
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(bs) {
  const xs = [...new Set(bs.flatMap(b => [b[0], b[1]]))].sort((a, b) => a - b), out = [];
  A.step('Check the height just right of every building edge.', A.grid('buildings [left, right, height]', bs), A.arr('edges', xs));
  xs.forEach((x, k) => {
    const cover = bs.filter(b => b[0] <= x && x < b[1]), h = Math.max(0, ...cover.map(b => b[2])), changed = !out.length || out[out.length - 1][1] !== h;
    if (changed) out.push([x, h]);
    A.step(`x = ${x}: covered by ${cover.length ? cover.map(b => b[2]).join(', ') : 'nothing'} → height ${h}. ${changed ? 'New key point.' : 'No change.'}`, A.arr('edges', xs, { hl: { [k]: 'cur' } }), A.arr('skyline', out.map(p => `[${p}]`), { hl: changed ? { [out.length - 1]: 'ok' } : {} }));
  });
  A.step(`Skyline complete: ${out.length} key points.`, A.arr('skyline', out.map(p => `[${p}]`)));
}
A.scenario('Classic city', '5 buildings', () => run([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]));
""",
        ),
        dict(
            name='Sweep line with a max-heap',
            idea='Sweep the x-coordinates; a max-heap of active buildings gives the current height, and every change is a key point.',
            approach=r"""
**Sweep.** The height can only change at a building edge. Visit the distinct edge x-coordinates in order. Push every building that starts
at or before `x` into a max-heap keyed by height, then pop buildings from the top whose `right <= x` (lazy removal: buried finished
buildings are removed once they reach the top). The heap top is the height just right of `x`; record `[x, h]` if it differs from the
last recorded height.

* Time: **O(n log n)** — sorting edges and heap operations.
* Space: **O(n)** — the heap and edge list.
""",
            code=r"""
class Skyline {
public:
    std::vector<std::vector<int>> getSkyline(const std::vector<std::vector<int>>& buildings) {
        int m = std::ssize(buildings);
        std::vector<int> xs(2 * m);
        for (int i = 0; i < m; ++i) {
            xs[2 * i] = buildings[i][0];
            xs[2 * i + 1] = buildings[i][1];
        }
        std::sort(xs.begin(), xs.end());
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<std::vector<int>> out;
        int next = 0;
        for (int k = 0; k < std::ssize(xs); ++k) {
            int x = xs[k];
            if (k > 0 && x == xs[k - 1]) continue;
            while (next < m && buildings[next][0] <= x) {
                heap.push({buildings[next][2], buildings[next][1]});
                ++next;
            }
            while (!heap.empty() && heap.top()[1] <= x) heap.pop();
            int h = heap.empty() ? 0 : heap.top()[0];
            if (out.empty() || out.back()[1] != h) out.push_back({x, h});
        }
        return out;
    }
};
""",
            trace=r"""
function run(bs) {
  const xs = [...new Set(bs.flatMap(b => [b[0], b[1]]))].sort((a, b) => a - b), out = []; let heap = [], next = 0;
  A.step('The outline can only change at a building edge. Sweep those x-coordinates from left to right.', A.grid('buildings [left, right, height]', bs), A.arr('edges', xs));
  xs.forEach((x, k) => {
    const added = [];
    while (next < bs.length && bs[next][0] <= x) { heap.push([bs[next][2], bs[next][1]]); added.push(bs[next][2]); next++; }
    heap.sort((a, b) => b[0] - a[0]);
    const gone = [];
    while (heap.length && heap[0][1] <= x) gone.push(heap.shift()[0]);
    const h = heap.length ? heap[0][0] : 0, changed = !out.length || out[out.length - 1][1] !== h;
    if (changed) out.push([x, h]);
    const what = [added.length ? `add height ${added.join(', ')}` : '', gone.length ? `drop finished ${gone.join(', ')}` : ''].filter(Boolean).join('; ');
    A.step(`x = ${x}: ${what || 'nothing new'}. Tallest active: ${h}. ${changed ? `Height changed → key point [${x}, ${h}].` : 'Same height, no key point.'}`,
      A.arr('edges', xs, { hl: { [k]: 'cur' } }), A.stack('heap (height, right)', heap.map(e => `${e[0]} (→${e[1]})`)), A.arr('skyline', out.map(p => `[${p}]`), { hl: changed ? { [out.length - 1]: 'ok' } : {} }));
  });
  A.step(`Skyline complete: ${out.length} key points.`, A.arr('skyline', out.map(p => `[${p}]`)));
}
A.scenario('Classic city', '5 buildings', () => run([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]));
A.scenario('Touching equal heights', '[[0,2,3],[2,5,3]]', () => run([[0, 2, 3], [2, 5, 3]]));
""",
        ),
    ],
)
