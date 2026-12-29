"""973. K Closest Points to Origin"""

PROBLEM = dict(
    num=973,
    slug='k-closest-points-to-origin',
    title='K Closest Points to Origin',
    diff='Medium',
    topic='Heap',
    spec=r"""
Return the `k` points closest to the origin `(0, 0)` by Euclidean distance, in any order.

**Example**
```
points = [[1,3],[-2,2]], k = 1          → [[-2,2]]
points = [[3,3],[5,-1],[-2,4]], k = 2   → [[3,3],[-2,4]]
```

**Constraints**
* `1 <= k <= points.length <= 10^4`
""",
    test=r"""
static KClosestPoints solution;

static std::set<std::vector<int>> set(const std::vector<std::vector<int>>& pts) {
    std::set<std::vector<int>> s;
    for (const std::vector<int>& p : pts) s.insert({p[0], p[1]});
    return s;
}

TEST(examples) {
    expectEqual(std::set<std::vector<int>>{{-2, 2}}, set(solution.kClosest({{1, 3}, {-2, 2}}, 1)));
    expectEqual(std::set<std::vector<int>>{{3, 3}, {-2, 4}}, set(solution.kClosest({{3, 3}, {5, -1}, {-2, 4}}, 2)));
}
""",
    versions=[
        dict(
            name='Sort all points',
            idea='Order the points by distance and take the first k.',
            approach=r"""
**Library sort.** The root of the distance is not needed: comparing the squares gives the same order.

* Time: **O(n log n)** — sorting all points.
* Space: **O(n)** — a copy of the array.
""",
            code=r"""
class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(std::vector<std::vector<int>> points, int k) {
        auto distance = [](const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; };
        std::sort(points.begin(), points.end(),
                  [&](const std::vector<int>& a, const std::vector<int>& b) { return distance(a) < distance(b); });
        points.resize(k);
        return points;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(P, k) {
  const D = P.map(p => p[0] ** 2 + p[1] ** 2), N = P.map(p => `(${p})`), Q = []; A.step('Compute the squared distances.', A.arr('points', N)); P.forEach((p, i) => { Q.push(`${N[i]}: ${D[i]}`); A.step(`${N[i]}: ${p[0] ** 2} + ${p[1] ** 2} = ${D[i]}.`, A.arr('points', N, { hl: { [i]: 'cur' } }), A.arr('point: squared distance', Q)); }); const I = P.map((_, i) => i).sort((a, b) => D[a] - D[b]); A.step('Sort by distance.', A.arr('sorted', I.map(i => Q[i]), { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step(`Take the first ${k}.`, A.arr('Result', I.slice(0, k).map(i => N[i])));
}
A.scenario('Two of four', 'k = 2', () => run([[3, 3], [5, -1], [-2, 4], [1, 1]], 2));
""",
        ),
        dict(
            name='Max-heap of size k',
            idea='Keep a max-heap of the k closest points seen so far; a closer point replaces the farthest one.',
            approach=r"""
**Bounded max-heap by squared distance.** Push each point; if the heap holds more than `k`, pop the farthest. Squared distances avoid
square roots and stay exact.

* Time: **O(n log k)** — n heap operations of size k.
* Space: **O(k)** — the heap.
""",
            code=r"""
class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(const std::vector<std::vector<int>>& points, int k) {
        auto closer = [](const std::vector<int>& a, const std::vector<int>& b) { return dist(a) < dist(b); };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(closer)> heap(closer);
        for (const std::vector<int>& p : points) {
            heap.push(p);  // the farthest point is on top
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<std::vector<int>> out;
        for (; !heap.empty(); heap.pop()) out.push_back(heap.top());
        return out;
    }

private:
    static int dist(const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; }
};
""",
            trace=r"""
function run(pts, k) {
  const d = p => p[0] * p[0] + p[1] * p[1], heap = [];
  const nodes = pts.map((p, i) => ({ id: i, label: `${p}`, x: 160 + p[0] * 25, y: 160 - p[1] * 25 })).concat([{ id: 'O', label: 'O', x: 160, y: 160 }]);
  pts.forEach((p, i) => {
    heap.push(i); heap.sort((a, b) => d(pts[b]) - d(pts[a]));
    const drop = heap.length > k ? heap.shift() : null;
    A.step(`Add (${p}) at squared distance ${d(p)}.${drop !== null ? ` More than ${k} points: drop the farthest, (${pts[drop]}).` : ''}`, A.graph('points', nodes, heap.map(j => ['O', j, d(pts[j])])), A.arr('max-heap (farthest first)', heap.map(j => `(${pts[j]}):${d(pts[j])}`), { hl: { 0: 'alt' } }));
  });
  A.step(`The ${k} closest points remain.`, A.text('Result', heap.map(j => `[${pts[j]}]`).join(' '), 'ok'));
}
A.scenario('k = 2', '[[3,3],[5,-1],[-2,4],[1,1]]', () => run([[3, 3], [5, -1], [-2, 4], [1, 1]], 2));
""",
        ),
        dict(
            name='Quickselect',
            idea='Split by a pivot distance and continue only on the side with position k.',
            approach=r"""
**Partition.** Move points that are closer than the pivot to the front. If the pivot lands at position `k`, the first `k` points are the closest ones. Otherwise, only one side is examined further. The order inside does not matter.

* Time: **O(n)** — on average with a random pivot; O(n²) in the worst case.
* Space: **O(1)** — the points are swapped in the array.
""",
            code=r"""
class KClosestPoints {
public:
    std::vector<std::vector<int>> kClosest(std::vector<std::vector<int>> points, int k) {
        int left = 0, right = std::ssize(points) - 1;
        std::mt19937 random(1);
        while (left < right) {
            std::swap(points[std::uniform_int_distribution<int>(left, right)(random)], points[right]);
            int pivot = distance(points[right]), next = left;
            for (int i = left; i < right; ++i)
                if (distance(points[i]) < pivot) std::swap(points[i], points[next++]);
            std::swap(points[next], points[right]);
            if (next == k) break;
            if (next < k) left = next + 1;
            else right = next - 1;
        }
        return {points.begin(), points.begin() + k};
    }

private:
    int distance(const std::vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(P, k) {
  const a = P.map(p => ({ n: `(${p})`, d: p[0] ** 2 + p[1] ** 2 })), V = (l, r, h) => A.arr('point: squared distance', a.map(x => `${x.n}: ${x.d}`), { range: [l, r], hl: h }); let l = 0, r = a.length - 1; A.step(`Bring the ${k} closest points to the front.`, V(l, r, {})); while (l < r) { const p = a[r].d; let q = l; A.step(`Pivot ${a[r].n} with distance ${p} (here always the last one).`, V(l, r, { [r]: 'alt' })); for (let i = l; i < r; i++) if (a[i].d < p) { [a[i], a[q]] = [a[q], a[i]]; q++; } [a[q], a[r]] = [a[r], a[q]]; A.step(`Closer points move to the front, the pivot lands at ${q}.`, V(l, r, { ...Object.fromEntries([...Array(q - l).keys()].map(i => [l + i, 'sel'])), [q]: 'ok' })); if (q === k) break; if (q < k) { l = q + 1; A.step(`${q} is before ${k}: continue on the right.`, V(l, r, {})); } else { r = q - 1; A.step(`${q} is after ${k}: continue on the left.`, V(l, r, {})); } } A.step(`The first ${k} are the closest.`, A.arr('Result', a.slice(0, k).map(x => x.n)));
}
A.scenario('Two of five', 'k = 2', () => run([[3, 3], [5, -1], [-2, 4], [1, 1], [0, 4]], 2));
A.scenario('Three of six', 'k = 3', () => run([[1, 0], [6, 0], [2, 2], [5, 5], [0, 3], [4, 1]], 3));
""",
        ),
    ],
)
