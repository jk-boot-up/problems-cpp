"""2276. Count Integers in Intervals"""

PROBLEM = dict(
    num=2276,
    slug='count-integers-in-intervals',
    title='Count Integers in Intervals',
    diff='Hard',
    topic='Design',
    spec=r"""
`add(left, right)` adds the interval `[left, right]` to a set of intervals. `count()` returns how many whole numbers lie in at least one interval.

**Example**
```
add(2,3), add(7,10), count() → 6
add(5,8), count() → 8
```

**Constraints**
* numbers up to `10^9`, up to `10^5` calls
""",
    test=r"""
TEST(examples) {
    CountIntervals c;
    expectEqual(0, c.count());
    c.add(2, 3);
    c.add(7, 10);
    expectEqual(6, c.count());
    c.add(5, 8);
    expectEqual(8, c.count());
    c.add(1, 20);
    expectEqual(20, c.count());
    c.add(4, 5);
    expectEqual(20, c.count());
    c.add(1000000000, 1000000000);
    expectEqual(21, c.count());
}
""",
    versions=[
        dict(
            name='List of intervals',
            idea='Compare the new interval with every stored one.',
            approach=r"""
**Without sorting.** All overlapping intervals leave the list and extend the new one. Since the stored intervals are disjoint, one pass is enough.

* Time: **O(n)** — for `add`; `count` takes O(1).
* Space: **O(n)** — the intervals.
""",
            code=r"""
class CountIntervals {
    std::vector<std::vector<int>> intervals;
    int count_ = 0;

public:
    void add(int left, int right) {
        std::vector<std::vector<int>> rest;
        int newLeft = left, newRight = right;
        for (const std::vector<int>& other : intervals) {
            if (other[1] < left || other[0] > right) {
                rest.push_back(other);
                continue;
            }
            newLeft = std::min(newLeft, other[0]);
            newRight = std::max(newRight, other[1]);
            count_ -= other[1] - other[0] + 1;
        }
        rest.push_back({newLeft, newRight});
        count_ += newRight - newLeft + 1;
        intervals = std::move(rest);
    }

    int count() { return count_; }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(Q) {
  let I = [], c = 0; const F = L => L.map(([a, b]) => `${a}–${b}`); A.step('The list is empty.', A.arr('intervals', [], { noIdx: true }), A.vars({ count: 0 })); for (const [l, r] of Q) { const O = I.map(([a, b]) => b >= l && a <= r); let x = l, y = r; I.forEach(([a, b], i) => { if (O[i]) { x = Math.min(x, a); y = Math.max(y, b); c -= b - a + 1; } }); if (I.length) A.step(`Compare ${l} to ${r} with all ${I.length} interval${I.length > 1 ? 's' : ''}: ${O.filter(Boolean).length} overlap${O.filter(Boolean).length === 1 ? 's' : ''}.`, A.arr('intervals', F(I), { noIdx: true, hl: Object.fromEntries(O.map((o, i) => [i, o ? 'bad' : 'sel'])) })); I = I.filter((_, i) => !O[i]); I.push([x, y]); c += y - x + 1; A.step(`Append ${x} to ${y}: ${c} numbers.`, A.arr('intervals', F(I), { noIdx: true, hl: { [I.length - 1]: 'ok' } }), A.vars({ count: c })); } A.step(`${c} numbers are covered.`, A.text('Result', c, 'ok'));
}
A.scenario('Several swallowed at once', '4 intervals', () => run([[1, 2], [4, 5], [9, 11], [2, 9]]));
""",
        ),
        dict(
            name='Sorted map of separate intervals',
            idea='Keep the intervals disjoint; a new one swallows all that it touches.',
            approach=r"""
**Merge on insertion.** A `std::map` stores each interval as `left → right`. The entry in front of `upper_bound(right)` is the last interval that begins at or before the new end. As long as it overlaps, remove it, subtract its size and extend the new interval. Each interval is removed at most once, so the work is spread over all calls.

* Time: **O(log n)** — amortised for `add`; `count` takes O(1).
* Space: **O(n)** — the intervals.
""",
            code=r"""
class CountIntervals {
    std::map<int, int> intervals;  // left -> right, without overlaps
    int covered = 0;

public:
    void add(int left, int right) {
        auto next = intervals.upper_bound(right);
        while (next != intervals.begin()) {
            auto other = std::prev(next);  // the last interval that starts at or before right
            if (other->second < left) break;
            left = std::min(left, other->first);
            right = std::max(right, other->second);
            covered -= other->second - other->first + 1;
            next = intervals.erase(other);
        }
        intervals[left] = right;
        covered += right - left + 1;
    }

    int count() { return covered; }
};
""",
            trace=r"""
function run(Q, m) {
  let I = [], c = 0; const V = (l, r) => [A.arr('number line', [...Array(m + 1).keys()], { noIdx: true, hl: { ...Object.fromEntries([...Array(m + 1).keys()].map(x => [x, I.some(([a, b]) => a <= x && x <= b) ? 'ok' : ''])), ...(l === undefined ? {} : Object.fromEntries([...Array(r - l + 1).keys()].map(i => [l + i, 'cur']))) } }), A.arr('intervals', I.map(([a, b]) => `${a}–${b}`), { noIdx: true }), A.vars({ count: c })]; A.step('There is no interval yet.', V()); for (let [l, r] of Q) { A.step(`Add ${l} to ${r}.`, V(l, r)); for (;;) { const o = I.filter(([a]) => a <= r).at(-1); if (!o || o[1] < l) break; I = I.filter(x => x !== o); c -= o[1] - o[0] + 1; l = Math.min(l, o[0]); r = Math.max(r, o[1]); A.step(`${o[0]} to ${o[1]} overlaps: remove it, the new interval is ${l} to ${r}.`, V(l, r)); } I.push([l, r]); I.sort((x, y) => x[0] - y[0]); c += r - l + 1; A.step(`Store ${l} to ${r}: ${c} numbers.`, V()); } A.step(`${c} numbers are covered.`, A.text('Result', c, 'ok'));
}
A.scenario('One overlap', '3 intervals', () => run([[2, 3], [7, 10], [5, 8]], 12));
A.scenario('Several swallowed at once', '4 intervals', () => run([[1, 2], [4, 5], [9, 11], [2, 9]], 12));
""",
        ),
    ],
)
