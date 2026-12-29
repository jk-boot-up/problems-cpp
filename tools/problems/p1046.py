"""1046. Last Stone Weight"""

PROBLEM = dict(
    num=1046,
    slug='last-stone-weight',
    title='Last Stone Weight',
    diff='Easy',
    topic='Heap',
    spec=r"""
Repeatedly smash the two heaviest stones `x <= y`: if equal, both vanish; otherwise a stone of weight `y - x` remains. Return the weight of
the last stone, or 0 if none remain.

**Example**
```
[2,7,4,1,8,1] → 1
```

**Constraints**
* `1 <= stones.length <= 30`
""",
    test=r"""
static LastStoneWeight solution;

TEST(examples) {
    expectEqual(1, solution.lastStoneWeight({2, 7, 4, 1, 8, 1}));
    expectEqual(1, solution.lastStoneWeight({1}));
    expectEqual(0, solution.lastStoneWeight({3, 3}));
}
""",
    versions=[
        dict(
            name='Sort again each time',
            idea='Sort the stones, smash the two last ones, and repeat.',
            approach=r"""
**Simulation.** After sorting, the two heaviest stones are at the end. Only one new stone comes in per round, but the list is sorted again.

* Time: **O(n² log n)** — up to `n` rounds with sorting; nearly sorted lists are faster in practice.
* Space: **O(n)** — the list.
""",
            code=r"""
class LastStoneWeight {
public:
    int lastStoneWeight(const std::vector<int>& stones) {
        std::vector<int> list(stones.begin(), stones.end());
        while (std::ssize(list) > 1) {
            std::sort(list.begin(), list.end());
            const int last = list.back();
            list.pop_back();
            const int last2 = list.back();
            list.pop_back();
            int rest = last - last2;
            if (rest > 0) list.push_back(rest);
        }
        return list.empty() ? 0 : list.front();
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); A.step('Take the two heaviest stones each time.', A.arr('stones', a)); while (a.length > 1) { a.sort((x, y) => x - y); const n = a.length, r = a[n - 1] - a[n - 2]; A.step(`Sorted. ${a[n - 1]} meets ${a[n - 2]}: ${r ? `${r} is left` : 'both disappear'}.`, A.arr('stones', a, { hl: { [n - 1]: 'cur', [n - 2]: 'cur' } })); a.splice(n - 2, 2); if (r) a.push(r); A.step(r ? `Append ${r}.` : 'Nothing is appended.', A.arr('stones', a, { hl: r ? { [a.length - 1]: 'ok' } : {} })); } A.step(a.length ? `The last stone weighs ${a[0]}.` : 'No stone is left.', A.text('Result', a[0] || 0, 'ok'));
}
A.scenario('Six stones', '[2,7,4,1,8,1]', () => run([2, 7, 4, 1, 8, 1]));
A.scenario('Two equal stones', '[3,3]', () => run([3, 3]));
""",
        ),
        dict(
            name='Max-heap simulation',
            idea='A max-heap always hands you the two heaviest stones to smash.',
            approach=r"""
**Max-heap.** Pop the two largest; push their difference if non-zero. Stop when at most one stone is left.

* Time: **O(n log n)** — about n rounds of heap operations.
* Space: **O(n)** — the heap.
""",
            code=r"""
class LastStoneWeight {
public:
    int lastStoneWeight(const std::vector<int>& stones) {
        std::priority_queue<int> heap;
        for (int s : stones) heap.push(s);
        while (std::ssize(heap) > 1) {
            int y = heap.top();
            heap.pop();
            int x = heap.top();
            heap.pop();
            if (y > x) heap.push(y - x);
        }
        return heap.empty() ? 0 : heap.top();
    }
};
""",
            trace=r"""
function run(stones) {
  const h = stones.slice().sort((a, b) => b - a);
  A.step('Keep the stones in a max-heap.', A.arr('heap (largest first)', h));
  while (h.length > 1) { const y = h.shift(), x = h.shift(); if (y > x) h.push(y - x); h.sort((a, b) => b - a); A.step(`Smash ${y} and ${x}: ${y > x ? `a stone of ${y - x} remains` : 'both vanish'}.`, A.arr('heap (largest first)', h, { hl: y > x ? { [h.indexOf(y - x)]: 'ok' } : {} })); }
  A.step(`Last stone: ${h[0] || 0}.`, A.text('Result', h[0] || 0, 'ok'));
}
A.scenario('Six stones', 'stones = [2,7,4,1,8,1]', () => run([2, 7, 4, 1, 8, 1]));
""",
        ),
    ],
)
