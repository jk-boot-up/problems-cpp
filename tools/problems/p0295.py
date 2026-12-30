"""295. Find Median from Data Stream"""

PROBLEM = dict(
    num=295,
    slug='find-median-from-data-stream',
    title='Find Median from Data Stream',
    diff='Hard',
    topic='Heap',
    spec=r"""
Implement `MedianFinder`:
* `addNum(int num)`: add a number from the stream;
* `double findMedian()`: the median of all numbers so far (the mean of the two middle values for an even count).

**Example**
```
addNum(1), addNum(2) → findMedian() = 1.5; addNum(3) → findMedian() = 2.0
```

**Constraints**
* `-10^5 <= num <= 10^5`; up to `5 * 10^4` calls; `findMedian` is called on a non-empty stream.
""",
    test=r"""
TEST(example) {
    MedianFinder m;
    m.addNum(1);
    m.addNum(2);
    expectEqual(1.5, m.findMedian());
    m.addNum(3);
    expectEqual(2.0, m.findMedian());
}

TEST(unsortedStream) {
    MedianFinder m;
    std::vector<int> stream = {5, 15, 1, 3, 8, 7, 9, 10};
    std::vector<double> expected = {5, 10, 5, 4, 5, 6, 7, 7.5};
    for (int i = 0; i < std::ssize(stream); ++i) {
        m.addNum(stream[i]);
        expectEqual(expected[i], m.findMedian());
    }
}
""",
    versions=[
        dict(
            name='Sorted list with binary insertion',
            idea='Keep every number in a sorted list; the median is in the middle.',
            approach=r"""
**Insertion sort, one value at a time.** Binary-search the insertion point and insert into a `std::vector`.

* Time: **O(n)** — per add, because inserting shifts the elements after the position; findMedian is O(1).
* Space: **O(n)** — the list.
""",
            code=r"""
class MedianFinder {
    std::vector<int> sorted;

public:
    void addNum(int num) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] < num) lo = mid + 1;
            else hi = mid;
        }
        sorted.insert(sorted.begin() + lo, num);
    }

    double findMedian() {
        int n = std::ssize(sorted);
        return n % 2 == 1 ? sorted[n / 2] : (sorted[n / 2 - 1] + static_cast<double>(sorted[n / 2])) / 2;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
A.scenario('Stream 5, 15, 1, 3, 8, 7', 'addNum each and read the median', () => {
  const s = [];
  for (const x of [5, 15, 1, 3, 8, 7]) {
    let lo = 0; while (lo < s.length && s[lo] < x) lo++;
    s.splice(lo, 0, x);
    const n = s.length, med = n % 2 ? s[n >> 1] : (s[n / 2 - 1] + s[n / 2]) / 2;
    A.step(`Insert ${x} at index ${lo}; ${s.length - lo - 1} value${s.length - lo - 1 === 1 ? '' : 's'} shift right. Median = ${med}.`, A.arr('sorted', s, { hl: { [lo]: 'ok', ...(n % 2 ? { [n >> 1]: 'alt' } : { [n / 2 - 1]: 'alt', [n / 2]: 'alt' }) } }));
  }
});
""",
        ),
        dict(
            name='Two heaps',
            idea='Keep the smaller half in a max-heap and the larger half in a min-heap; the median sits on their tops.',
            approach=r"""
**Balanced halves.** `low` is a max-heap holding the smaller half; `high` a min-heap holding the larger half, with `low` allowed one
extra element. To add: push into `low`, move `low`'s top to `high` (keeps every value in `low` ≤ every value in `high`), and if `high`
grew bigger than `low`, move its top back.

* Time: **O(log n)** — per add (a few heap operations); findMedian is O(1).
* Space: **O(n)** — both heaps together hold every number.
""",
            code=r"""
class MedianFinder {
    std::priority_queue<int> low;
    std::priority_queue<int, std::vector<int>, std::greater<>> high;

public:
    void addNum(int num) {
        low.push(num);
        high.push(low.top());
        low.pop();
        if (std::ssize(high) > std::ssize(low)) {
            low.push(high.top());
            high.pop();
        }
    }

    double findMedian() {
        return std::ssize(low) > std::ssize(high) ? low.top() : (low.top() + static_cast<double>(high.top())) / 2;
    }
};
""",
            trace=r"""
A.scenario('Stream 5, 15, 1, 3, 8, 7', 'addNum each and read the median', () => {
  const low = [], high = [];
  const view = (msg) => A.step(msg, A.arr('low: max-heap (smaller half)', low.slice().sort((a, b) => b - a), { hl: { 0: 'sel' } }), A.arr('high: min-heap (larger half)', high.slice().sort((a, b) => a - b), { hl: { 0: 'alt' } }));
  view('The smaller half lives in a max-heap and the larger half in a min-heap. The median is at their tops.');
  for (const x of [5, 15, 1, 3, 8, 7]) {
    low.push(x); low.sort((a, b) => b - a); const moved = low.shift(); high.push(moved); high.sort((a, b) => a - b);
    let back = null; if (high.length > low.length) { back = high.shift(); low.push(back); }
    const med = low.length > high.length ? Math.max(...low) : (Math.max(...low) + Math.min(...high)) / 2;
    view(`addNum(${x}): pass the largest of the low half (${moved}) up to high${back !== null ? `, then move ${back} back so low stays at least as big` : ''}. Median = ${med}.`);
  }
});
""",
        ),
    ],
)
