"""1760. Minimum Limit of Balls in a Bag"""

PROBLEM = dict(
    num=1760,
    slug='minimum-limit-of-balls-in-a-bag',
    title='Minimum Limit of Balls in a Bag',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
One operation divides a bag of balls into two non-empty bags. With at most `maxOperations`, return the smallest possible size of the largest bag.

**Example**
```
[9], maxOperations = 2       → 3
[2,4,8,2], maxOperations = 4 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, values up to `10^9`
""",
    test=r"""
static MinimumBagLimit solution;

TEST(examples) {
    expectEqual(3, solution.minimumSize({9}, 2));
    expectEqual(2, solution.minimumSize({2, 4, 8, 2}, 4));
    expectEqual(7, solution.minimumSize({7, 17}, 2));
    expectEqual(500000000, solution.minimumSize({1000000000, 1000000000}, 2));
}
""",
    versions=[
        dict(
            name='Split the bag with the largest parts',
            idea='Give each operation to the bag whose largest part is currently the biggest.',
            approach=r"""
**Heap of bags.** Each original bag remembers into how many parts it is divided; its largest part is `⌈size / parts⌉`. Every operation adds one part to the bag at the top. Correct, but the number of operations can be huge.

* Time: **O((n + k) log n)** — `k` operations.
* Space: **O(n)** — the heap.
""",
            code=r"""
class MinimumBagLimit {
public:
    int minimumSize(const std::vector<int>& nums, int maxOperations) {
        auto bagsOrder = [&](const std::vector<int>& a, const std::vector<int>& b) { return largest(b) > largest(a); };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(bagsOrder)> bags(bagsOrder);
        for (int x : nums) bags.push({x, 1});
        for (int k = 0; k < maxOperations; ++k) {
            std::vector<int> bag = bags.top();
            bags.pop();
            ++bag[1];
            bags.push(std::move(bag));
        }
        return largest(bags.top());
    }

private:
    int largest(const std::vector<int>& bag) { return (bag[0] - 1) / bag[1] + 1; }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  const b = a.map(x => [x, 1]), L = x => Math.ceil(x[0] / x[1]); const V = h => [A.arr('bags', a, { hl: h }), A.arr('parts', b.map(x => x[1])), A.arr('largest part', b.map(L), { hl: h })]; A.step('Every bag starts as one part.', V({})); for (let i = 1; i <= k; i++) { const m = b.map(L), j = m.indexOf(Math.max(...m)); b[j][1]++; A.step(`Operation ${i}: divide the bag of ${b[j][0]} into ${b[j][1]} parts, the largest is now ${L(b[j])}.`, V({ [j]: 'ok' })); } const r = Math.max(...b.map(L)); A.step(`Largest bag: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four bags', 'maxOperations = 4', () => run([2, 4, 8, 2], 4));
""",
        ),
        dict(
            name='Search the largest bag size',
            idea='For a limit, the number of splits is easy to count; find the smallest limit that is affordable.',
            approach=r"""
**Binary search on the answer.** To bring a bag of `x` balls to at most `limit`, it must become `⌈x / limit⌉` bags, which takes `(x - 1) / limit` operations. A larger limit needs no more operations, so the smallest feasible one can be searched.

* Time: **O(n log V)** — `V` is the largest bag.
* Space: **O(1)**
""",
            code=r"""
class MinimumBagLimit {
public:
    int minimumSize(const std::vector<int>& nums, int maxOperations) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int limit = std::midpoint(lo, hi);
            long long operations = 0;
            for (int x : nums) operations += (x - 1) / limit;
            if (operations <= maxOperations) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a, k) {
  let l = 1, h = Math.max(...a); A.step(`Search the smallest limit that needs at most ${k} operations.`, A.arr('bags', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h) >> 1, o = a.map(x => Math.floor((x - 1) / m)), s = o.reduce((x, y) => x + y), ok = s <= k; A.step(`Limit ${m}: ${s} operations. ${ok ? 'Affordable: try smaller.' : 'Too many: go larger.'}`, A.arr('bags', a, { hl: Object.fromEntries(o.map((x, i) => [i, x ? 'cur' : ''])) }), A.arr('splits', o), A.vars({ low: l, high: h })); if (ok) h = m; else l = m + 1; } A.step(`Smallest limit: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Four bags', 'maxOperations = 4', () => run([2, 4, 8, 2], 4));
A.scenario('One bag', 'maxOperations = 2', () => run([9], 2));
""",
        ),
    ],
)
