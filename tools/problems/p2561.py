"""2561. Rearranging Fruits"""

PROBLEM = dict(
    num=2561,
    slug='rearranging-fruits',
    title='Rearranging Fruits',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Both baskets hold `n` fruits. Swapping a fruit from each basket costs the smaller of the two prices. Return the lowest total cost to make both baskets equal (as multisets), or -1.

**Example**
```
[4,2,2,2], [1,4,1,2] → 1
[2,3,4,1], [3,2,5,1] → -1
```

**Constraints**
* `1 <= n <= 10^5`, prices up to `10^9`
""",
    test=r"""
static RearrangingFruits solution;

TEST(examples) {
    expectEqual(1LL, solution.minCost({4, 2, 2, 2}, {1, 4, 1, 2}));
    expectEqual(-1LL, solution.minCost({2, 3, 4, 1}, {3, 2, 5, 1}));
    expectEqual(0LL, solution.minCost({5}, {5}));
    expectEqual(4LL, solution.minCost({1, 1, 8, 8, 9, 9}, {1, 1, 7, 7, 6, 6}));
}
""",
    versions=[
        dict(
            name='Sort both baskets',
            idea='Remove common fruits with two pointers and match the cheapest surplus with the most expensive one.',
            approach=r"""
**Two lists.** Merge the sorted baskets: equal fruits stay. What is only in one basket goes to its surplus list, where every price must occur in pairs, one of which moves. Pair the lists in opposite order, so that the cheap fruits of both sides pay.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the surplus lists.
""",
            code=r"""
class RearrangingFruits {
public:
    long long minCost(const std::vector<int>& basket1, const std::vector<int>& basket2) {
        std::vector<int> a = basket1;
        std::vector<int> b = basket2;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        std::vector<int> fromA;
        std::vector<int> fromB;
        int n = std::ssize(a), i = 0, j = 0;
        while (i < n || j < n) {
            if (i < n && j < n && a[i] == b[j]) {
                ++i;
                ++j;
            } else if (j == n || (i < n && a[i] < b[j])) {
                if (i + 1 == n || a[i + 1] != a[i]) return -1;
                fromA.push_back(a[i]);
                i += 2;
            } else {
                if (j + 1 == n || b[j + 1] != b[j]) return -1;
                fromB.push_back(b[j]);
                j += 2;
            }
        }
        long long cost = 0;
        int cheapest = std::min(a[0], b[0]), m = std::ssize(fromA);
        for (int k = 0; k < m; ++k) cost += std::min(2 * cheapest, std::min(fromA[k], fromB[m - 1 - k]));
        return cost;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, b) {
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const P = [], Q = [], n = a.length; let i = 0, j = 0; const V = (h, g) => [A.arr('basket 1', a, { hl: h }), A.arr('basket 2', b, { hl: g }), A.arr('leave basket 1', P), A.arr('leave basket 2', Q)]; A.step('Sort both baskets.', V({}, {})); while (i < n || j < n) { if (i < n && j < n && a[i] === b[j]) { A.step(`${a[i]} is in both: it stays.`, V({ [i]: 'ok' }, { [j]: 'ok' })); i++; j++; } else if (j === n || (i < n && a[i] < b[j])) { P.push(a[i]); A.step(`Two fruits of ${a[i]} only in basket 1: one must leave.`, V({ [i]: 'cur', [i + 1]: 'cur' }, {})); i += 2; } else { Q.push(b[j]); A.step(`Two fruits of ${b[j]} only in basket 2: one must leave.`, V({}, { [j]: 'cur', [j + 1]: 'cur' })); j += 2; } } let s = 0; const mn = Math.min(a[0], b[0]); P.forEach((x, k) => { const y = Q[P.length - 1 - k], c = Math.min(x, y, 2 * mn); s += c; A.step(`Pair ${x} with ${y}: cost min(${x}, ${y}, 2 × ${mn}) = ${c}.`, A.arr('leave basket 1', P, { hl: { [k]: 'cur' } }), A.arr('leave basket 2', Q, { hl: { [P.length - 1 - k]: 'cur' } }), A.vars({ cost: s })); }); A.step(`Total cost ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Cheap helper', '6 fruits each', () => run([1, 1, 8, 8, 9, 9], [1, 1, 7, 7, 6, 6]));
""",
        ),
        dict(
            name='Count the surplus, use the cheapest as helper',
            idea='Move the cheap half of the surplus fruits directly, or swap twice with the cheapest fruit of all.',
            approach=r"""
**Surplus.** Count each price: plus for basket 1, minus for basket 2. An odd difference is impossible to fix. Half of each difference has to change sides. With `m` moving fruits there are `m / 2` swaps, and the cheaper half pays. Instead of a direct swap, two swaps with the cheapest fruit of all cost `2 · min`.

* Time: **O(n log n)** — the sorted map.
* Space: **O(n)** — counts and moving fruits.
""",
            code=r"""
class RearrangingFruits {
public:
    long long minCost(const std::vector<int>& basket1, const std::vector<int>& basket2) {
        std::map<int, int> surplus;  // cost -> how many more basket1 has
        for (int x : basket1) ++surplus[x];
        for (int x : basket2) --surplus[x];
        long long moving = 0;
        for (const auto& [value, n] : surplus) {
            if (n % 2 != 0) return -1;
            moving += std::abs(n) / 2;
        }
        long long swaps = moving / 2, cost = 0;
        int cheapest = surplus.begin()->first;
        for (const auto& [value, n] : surplus) {
            long long now = std::min<long long>(swaps, std::abs(n) / 2);
            cost += now * std::min(value, 2 * cheapest);
            swaps -= now;
        }
        return cost;
    }
};
""",
            trace=r"""
function run(a, b) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); b.forEach(x => (c[x] = (c[x] || 0) - 1)); const K = Object.keys(c).map(Number), mn = K[0]; A.step('Count the surplus: plus for basket 1, minus for basket 2.', A.arr('basket 1', a), A.arr('basket 2', b), A.map('surplus', c)); const o = K.find(k => c[k] % 2); if (o !== undefined) { A.step(`Price ${o} occurs an odd number of times in total.`, A.map('surplus', c, { hl: o })); A.step('It cannot be divided equally.', A.text('Result', -1, 'bad')); return; } const M = K.flatMap(k => new Array(Math.abs(c[k]) / 2).fill(k)); A.step('Half of each surplus has to change sides.', A.arr('moving fruits', M)); let s = 0; const h = M.length / 2; A.step(`${M.length} moving fruits make ${h} swap${h === 1 ? '' : 's'}; the cheaper fruit pays.`, A.arr('moving fruits', M, { hl: Object.fromEntries([...Array(h).keys()].map(i => [i, 'ok'])) })); for (let i = 0; i < h; i++) { const p = Math.min(M[i], 2 * mn); s += p; A.step(M[i] <= 2 * mn ? `Swap directly for ${M[i]}.` : `Direct cost ${M[i]}; two swaps with the cheapest fruit cost only 2 × ${mn} = ${2 * mn}.`, A.arr('moving fruits', M, { hl: { [i]: 'cur' } }), A.vars({ cost: s })); } A.step(`Total cost ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('One swap', '4 fruits each', () => run([4, 2, 2, 2], [1, 4, 1, 2]));
A.scenario('Cheap helper', '6 fruits each', () => run([1, 1, 8, 8, 9, 9], [1, 1, 7, 7, 6, 6]));
A.scenario('Impossible', '4 fruits each', () => run([2, 3, 4, 1], [3, 2, 5, 1]));
""",
        ),
    ],
)
