"""3477. Fruits Into Baskets II"""

PROBLEM = dict(
    num=3477,
    slug='fruits-into-baskets-ii',
    title='Fruits Into Baskets II',
    diff='Easy',
    topic='Segment Tree',
    spec=r"""
Each fruit type is placed from left to right into the leftmost free basket with at least its quantity; each basket holds only one type. Return how many types remain without a basket.

**Example**
```
fruits = [4,2,5], baskets = [3,5,4] → 1
fruits = [3,6,1], baskets = [6,4,7] → 0
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static FruitsIntoBaskets solution;

TEST(examples) {
    expectEqual(1, solution.numOfUnplacedFruits({4, 2, 5}, {3, 5, 4}));
    expectEqual(0, solution.numOfUnplacedFruits({3, 6, 1}, {6, 4, 7}));
    expectEqual(1, solution.numOfUnplacedFruits({9}, {8}));
}
""",
    versions=[
        dict(
            name='Look at each basket',
            idea='Search the first free and sufficient basket from the left.',
            approach=r"""
**Simulation.** With at most 100 baskets, two loops are completely sufficient.

* Time: **O(n²)** — all baskets for each type.
* Space: **O(n)** — a mark per basket.
""",
            code=r"""
class FruitsIntoBaskets {
public:
    int numOfUnplacedFruits(const std::vector<int>& fruits, const std::vector<int>& baskets) {
        std::vector<bool> used(baskets.size());
        int unplaced = 0;
        for (int fruit : fruits) {
            int b = 0;
            while (b < std::ssize(baskets) && (used[b] || baskets[b] < fruit)) ++b;
            if (b == std::ssize(baskets)) ++unplaced;
            else used[b] = true;
        }
        return unplaced;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(F, B) {
  const U = {}; let u = 0; A.step('Place the fruits from left to right.', A.arr('fruits', F), A.arr('baskets', B)); F.forEach((f, k) => { let b = 0; for (; b < B.length; b++) { const o = !U[b] && B[b] >= f; A.step(`Fruit ${f}, basket ${b}: ${U[b] ? 'already used' : o ? 'fits' : 'too small'}.`, A.arr('fruits', F, { hl: { [k]: 'cur' } }), A.arr('baskets', B, { hl: { ...U, [b]: o ? 'ok' : 'bad' } }), A.vars({ unplaced: u })); if (o) break; } if (b === B.length) { u++; A.step(`Fruit ${f} remains.`, A.arr('fruits', F, { hl: { [k]: 'bad' } }), A.vars({ unplaced: u })); } else U[b] = 'sel'; }); A.step(`${u} type${u === 1 ? '' : 's'} without a basket.`, A.text('Result', u, u ? 'bad' : 'ok'));
}
A.scenario('One type is left', '3 baskets', () => run([4, 2, 5], [3, 5, 4]));
""",
        ),
        dict(
            name='Leftmost basket that is large enough',
            idea='A segment tree over the capacities finds the first fitting basket on the way down.',
            approach=r"""
**Maximum of each range.** Every node stores the largest free capacity of its range. If the root is too small, no basket fits. Otherwise, go down: to the left child if its maximum is sufficient, else to the right one. The leaf reached is the leftmost fitting basket; set it to 0 and update the way up.

* Time: **O(n log n)** — one way down and up per fruit.
* Space: **O(n)** — the tree.
""",
            code=r"""
class FruitsIntoBaskets {
public:
    int numOfUnplacedFruits(const std::vector<int>& fruits, const std::vector<int>& baskets) {
        int size = 1;
        while (size < std::ssize(baskets)) size *= 2;
        std::vector<int> max(2 * size);
        std::copy_n(baskets.begin(), std::ssize(baskets), max.begin() + size);
        for (int i = size - 1; i > 0; --i) max[i] = std::max(max[2 * i], max[2 * i + 1]);
        int unplaced = 0;
        for (int fruit : fruits) {
            if (max[1] < fruit) {
                ++unplaced;
                continue;
            }
            int node = 1;
            while (node < size) node = max[2 * node] >= fruit ? 2 * node : 2 * node + 1;
            max[node] = 0;
            while ((node /= 2) > 0) max[node] = std::max(max[2 * node], max[2 * node + 1]);
        }
        return unplaced;
    }
};
""",
            trace=r"""
function run(F, B) {
  let z = 1, u = 0; while (z < B.length) z *= 2; const M = new Array(2 * z).fill(0); B.forEach((b, i) => (M[z + i] = b)); for (let i = z - 1; i; i--) M[i] = Math.max(M[2 * i], M[2 * i + 1]); const T = P => { const h = {}, b = i => { if (i >= 2 * z) return null; const n = A.node(M[i]); if (P && i in P) h[n.id] = P[i]; n.left = b(2 * i); n.right = b(2 * i + 1); return n; }; const r = b(1); return A.tree('largest free capacity', r, { hl: h }); }; A.step('Leaves are the baskets, inner nodes the maximum below.', A.arr('fruits', F), A.arr('baskets', B), T()); F.forEach((f, k) => { if (M[1] < f) { u++; A.step(`Fruit ${f}: even the largest capacity ${M[1]} is too small.`, A.arr('fruits', F, { hl: { [k]: 'bad' } }), T({ 1: 'bad' }), A.vars({ unplaced: u })); return; } let n = 1; const P = { 1: 'cur' }; while (n < z) { n = M[2 * n] >= f ? 2 * n : 2 * n + 1; P[n] = 'cur'; } P[n] = 'ok'; A.step(`Fruit ${f}: go left whenever the maximum there is sufficient. Basket ${n - z} is found.`, A.arr('fruits', F, { hl: { [k]: 'cur' } }), T(P)); M[n] = 0; while ((n >>= 1)) M[n] = Math.max(M[2 * n], M[2 * n + 1]); A.step('Mark the basket as used and update the maxima above.', A.arr('fruits', F, { hl: { [k]: 'ok' } }), T(P), A.vars({ unplaced: u })); }); A.step(`${u} type${u === 1 ? '' : 's'} without a basket.`, A.text('Result', u, u ? 'bad' : 'ok'));
}
A.scenario('One type is left', '3 baskets', () => run([4, 2, 5], [3, 5, 4]));
A.scenario('Everything fits', '4 baskets', () => run([3, 6, 1, 2], [6, 4, 7, 2]));
""",
        ),
    ],
)
