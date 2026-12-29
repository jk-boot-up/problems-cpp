"""846. Hand of Straights"""

PROBLEM = dict(
    num=846,
    slug='hand-of-straights',
    title='Hand of Straights',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Can the cards in `hand` be rearranged into groups of `groupSize` **consecutive** values?

**Example**
```
hand = [1,2,3,6,2,3,4,7,8], groupSize = 3 → true ([1,2,3],[2,3,4],[6,7,8])
hand = [1,2,3,4,5], groupSize = 4          → false
```

**Constraints**
* `1 <= hand.length <= 10^4`; `1 <= groupSize <= hand.length`
""",
    test=r"""
static HandOfStraights solution;

TEST(examples) {
    expectTrue(solution.isNStraightHand({1, 2, 3, 6, 2, 3, 4, 7, 8}, 3));
    expectFalse(solution.isNStraightHand({1, 2, 3, 4, 5}, 4));
    expectTrue(solution.isNStraightHand({8, 10, 12}, 1));
}
""",
    versions=[
        dict(
            name='Take the smallest card from a heap',
            idea='Begin a group with the smallest card and take the following ones out.',
            approach=r"""
**Direct simulation.** The smallest remaining card must begin a group, so the rest of the group is fixed. The heap finds the minimum quickly, but removing a certain card needs a search through the heap.

* Time: **O(n²)** — a linear search for each removed card.
* Space: **O(n)** — the heap.
""",
            code=r"""
class HandOfStraights {
public:
    bool isNStraightHand(const std::vector<int>& hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;
        std::vector<int> cards = hand;
        std::make_heap(cards.begin(), cards.end(), std::greater<>());
        while (!cards.empty()) {
            std::pop_heap(cards.begin(), cards.end(), std::greater<>());
            int first = cards.back();
            cards.pop_back();
            for (int i = 1; i < groupSize; ++i)
                if (!remove(cards, first + i)) return false;
        }
        return true;
    }

private:
    bool remove(std::vector<int>& heap, int card) {
        auto place = std::find(heap.begin(), heap.end(), card);
        if (place == heap.end()) return false;
        *place = heap.back();
        heap.pop_back();
        std::make_heap(heap.begin(), heap.end(), std::greater<>());
        return true;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(h, k) {
  const C = h.slice().sort((a, b) => a - b), G = []; A.step(`Build groups of ${k}.`, A.arr('hand', h)); if (h.length % k) { A.step(`${h.length} cards cannot be divided into groups of ${k}.`, A.text('Result', false, 'bad')); return; } while (C.length) { const f = C.shift(), g = [f]; A.step(`${f} is the smallest card and begins a group.`, A.arr('group', g, { noIdx: true, hl: { 0: 'cur' } }), A.arr('other cards', C, { noIdx: true }), A.arr('finished', G, { noIdx: true })); for (let i = 1; i < k; i++) { const j = C.indexOf(f + i); if (j < 0) { A.step(`${f + i} is missing.`, A.arr('group', g, { noIdx: true }), A.arr('other cards', C, { noIdx: true }), A.text('Result', false, 'bad')); return; } g.push(f + i); C.splice(j, 1); } G.push(g.join(' ')); A.step(`Take the following cards: ${g.join(', ')}.`, A.arr('group', g, { noIdx: true, hl: Object.fromEntries(g.map((_, i) => [i, 'ok'])) }), A.arr('other cards', C, { noIdx: true }), A.arr('finished', G, { noIdx: true })); } A.step('All cards are used.', A.arr('finished', G, { noIdx: true }), A.text('Result', true, 'ok'));
}
A.scenario('Possible', '[1,2,3,6,2,3,4,7,8], groups of 3', () => run([1, 2, 3, 6, 2, 3, 4, 7, 8], 3));
A.scenario('Card is missing', '[1,2,4,5,7,9], groups of 2', () => run([1, 2, 4, 5, 7, 9], 2));
""",
        ),
        dict(
            name='Sort + counts',
            idea='The smallest remaining card must start a group, so greedily build groups from the smallest card up.',
            approach=r"""
**Greedy from the smallest.** Count cards in a `MyHashMap` and sort the distinct values. For each value `v` (ascending) with count `c > 0`,
it must start `c` groups: every value `v+1 … v+groupSize-1` needs at least `c` copies, which are then used up.

* Time: **O(n log n)** — sorting dominates.
* Space: **O(n)** — counts and the sorted values.
""",
            code=r"""
class HandOfStraights {
public:
    bool isNStraightHand(const std::vector<int>& hand, int groupSize) {
        if (std::ssize(hand) % groupSize != 0) return false;
        MyHashMap<int, int> count;
        for (int c : hand) ++count[c];
        std::vector<int> values = hand;
        std::sort(values.begin(), values.end());
        for (int v : values) {
            int c = count.at(v);
            if (c == 0) continue;
            for (int x = v; x < v + groupSize; ++x) {
                int have = count.getOrDefault(x, 0);
                if (have < c) return false;
                count[x] = have - c;
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(hand, k) {
  const cnt = new Map(); hand.forEach(c => cnt.set(c, (cnt.get(c) || 0) + 1));
  const vals = [...cnt.keys()].sort((a, b) => a - b), groups = [];
  A.step(`Count the cards. The smallest remaining card must start a group of ${k}.`, A.hashTable('counts', cnt));
  for (const v of vals) {
    const c = cnt.get(v); if (!c) continue;
    for (let x = v; x < v + k; x++) { const have = cnt.get(x) || 0; if (have < c) { A.step(`${v} must start ${c} group${c > 1 ? 's' : ''}, but only ${have} card${have === 1 ? '' : 's'} of ${x} remain. Impossible.`, A.hashTable('counts', cnt, { hl: x }), A.text('Result', 'false', 'bad')); return; } cnt.set(x, have - c); }
    for (let g = 0; g < c; g++) groups.push(`[${[...Array(k)].map((_, t) => v + t)}]`);
    A.step(`Start ${c} group${c > 1 ? 's' : ''} at ${v}: ${[...Array(k)].map((_, t) => v + t).join(', ')}.`, A.hashTable('counts', cnt), A.arr('groups', groups));
  }
  A.step('Every card is in a group.', A.text('Result', 'true', 'ok'));
}
A.scenario('Possible', 'hand = [1,2,3,6,2,3,4,7,8], groupSize = 3', () => run([1, 2, 3, 6, 2, 3, 4, 7, 8], 3));
A.scenario('Impossible', 'hand = [1,2,3,4,5], groupSize = 4', () => run([1, 2, 3, 4, 5], 4));
""",
        ),
    ],
)
