"""2336. Smallest Number in Infinite Set"""

PROBLEM = dict(
    num=2336,
    slug='smallest-number-in-infinite-set',
    title='Smallest Number in Infinite Set',
    diff='Medium',
    topic='Heap',
    spec=r"""
The set initially contains every positive integer. Implement:
* `popSmallest()`: remove and return the smallest number;
* `addBack(num)`: put `num` back if it is not already in the set.

**Example**
```
addBack(2); popSmallest() → 1; popSmallest() → 2; popSmallest() → 3;
addBack(1); popSmallest() → 1; popSmallest() → 4; popSmallest() → 5
```

**Constraints**
* `1 <= num <= 1000`; at most 1000 calls.
""",
    test=r"""
TEST(example) {
    SmallestInfiniteSet s;
    s.addBack(2);
    expectEqual(1, s.popSmallest());
    expectEqual(2, s.popSmallest());
    expectEqual(3, s.popSmallest());
    s.addBack(1);
    s.addBack(1);
    expectEqual(1, s.popSmallest());
    expectEqual(4, s.popSmallest());
    expectEqual(5, s.popSmallest());
}
""",
    versions=[
        dict(
            name='Set of removed numbers',
            idea='Count up from 1 to the first number that was not removed.',
            approach=r"""
**Store the gaps.** The infinite set is described by what is missing. Adding back means to forget the removal. Each `popSmallest` begins the search at 1 again.

* Time: **O(n)** — for `popSmallest` after `n` removals; O(1) for `addBack`.
* Space: **O(n)** — the removed numbers.
""",
            code=r"""
class SmallestInfiniteSet {
    MyHashSet<int> removed;

public:
    int popSmallest() {
        int x = 1;
        while (!removed.insert(x)) ++x;
        return x;
    }

    void addBack(int num) { removed.erase(num); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const R = new Set(); A.step('Nothing is removed.', A.hashTable('removed', R)); for (const [o, k] of O) { if (o === 'pop') { let x = 1; while (R.has(x)) x++; R.add(x); A.step(`popSmallest(): ${x > 1 ? `${x - 1} number${x > 2 ? 's are' : ' is'} missing in front, ` : ''}return ${x}.`, A.hashTable('removed', R, { hl: x }), A.text('Returned', x, 'ok')); } else { const h = R.delete(k); A.step(h ? `addBack(${k}): no longer removed.` : `addBack(${k}): it is still in the set, no change.`, A.hashTable('removed', R)); } }
}
A.scenario('Remove and add back', 'addBack 2, three times pop, addBack 1, three times pop', () => run([['add', 2], ['pop'], ['pop'], ['pop'], ['add', 1], ['pop'], ['pop'], ['pop']]));
""",
        ),
        dict(
            name='Counter + min-heap of returned numbers',
            idea="Numbers from 'next' upward are implicitly present; returned numbers below 'next' live in a min-heap (with a set to avoid duplicates).",
            approach=r"""
**Two parts.** `next` is the smallest number never popped; everything from `next` upward is present. Numbers added back below `next` go into a
min-heap, with a `MyHashSet` to prevent duplicates. `popSmallest` takes from the heap if it is not empty, otherwise returns `next++`.

* Time: **O(log n)** — per operation.
* Space: **O(n)** — the heap and set.
""",
            code=r"""
class SmallestInfiniteSet {
    int next = 1;
    std::priority_queue<int, std::vector<int>, std::greater<>> returned;
    MyHashSet<int> inHeap;

public:
    int popSmallest() {
        if (!returned.empty()) {
            int x = returned.top();
            returned.pop();
            inHeap.erase(x);
            return x;
        }
        return next++;
    }

    void addBack(int num) {
        if (num < next && inHeap.insert(num)) returned.push(num);
    }
};
""",
            trace=r"""
A.scenario('LeetCode example', 'addBack 2 · pop ×3 · addBack 1 · pop ×3', () => {
  let next = 1; const heap = [];
  const view = msg => A.step(msg, A.vars({ next }), A.arr('returned numbers (min-heap)', heap.slice().sort((a, b) => a - b)));
  const pop = () => { let x; if (heap.length) { heap.sort((a, b) => a - b); x = heap.shift(); view(`popSmallest() → ${x}, taken from the returned numbers.`); } else { x = next++; view(`popSmallest() → ${x}, the counter; it advances to ${next}.`); } };
  const add = x => { if (x < next && !heap.includes(x)) { heap.push(x); view(`addBack(${x}): ${x} was popped before, so put it in the heap.`); } else view(`addBack(${x}): ${x} is already in the set; nothing changes.`); };
  view('Every number from next upward is in the set. Numbers given back below next go into a min-heap.');
  add(2); pop(); pop(); pop(); add(1); add(1); pop(); pop(); pop();
});
""",
        ),
    ],
)
