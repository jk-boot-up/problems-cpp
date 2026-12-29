"""1122. Relative Sort Array"""

PROBLEM = dict(
    num=1122,
    slug='relative-sort-array',
    title='Relative Sort Array',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Sort `arr1` so that its elements follow the order of `arr2` (different values, all contained in `arr1`); the others come at the end in ascending order.

**Example**
```
[2,3,1,3,2,4,6,7,9,2,19], [2,1,4,3,9,6] → [2,2,2,1,4,3,3,9,6,7,19]
[28,6,22,8,44,17], [22,28,8,6]          → [22,28,8,6,17,44]
```

**Constraints**
* up to `1000` elements, values from 0 to 1000
""",
    test=r"""
static RelativeSortArray solution;

TEST(examples) {
    expectEqual({2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19},
                solution.relativeSortArray({2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19}, {2, 1, 4, 3, 9, 6}));
    expectEqual({22, 28, 8, 6, 17, 44}, solution.relativeSortArray({28, 6, 22, 8, 44, 17}, {22, 28, 8, 6}));
    expectEqual({5, 1, 3}, solution.relativeSortArray({3, 1, 5}, {5}));
}
""",
    versions=[
        dict(
            name='Sort with a rank map',
            idea='Compare by the position in arr2 first, then by value.',
            approach=r"""
**Comparator.** The map stores the position of every value of `arr2`; all others get the same rank behind them, so that the value decides. Works for any range of values.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — map and sorted copy.
""",
            code=r"""
class RelativeSortArray {
public:
    std::vector<int> relativeSortArray(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        MyHashMap<int, int> rank;
        for (int i = 0; i < std::ssize(arr2); ++i) rank[arr2[i]] = i;
        const int last = std::ssize(arr2);  // the rank of every value that is not in arr2
        std::vector<int> out = arr1;
        std::sort(out.begin(), out.end(), [&](int a, int b) {
            int p = rank.getOrDefault(a, last), q = rank.getOrDefault(b, last);
            return p != q ? p < q : a < b;
        });
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, b) {
  const R = x => (b.includes(x) ? b.indexOf(x) : b.length), s = a.slice(); A.step('The rank is the position in arr2; unknown values rank last.', A.arr('arr1', a), A.arr('arr2', b), A.arr('rank', a.map(R))); const c = (x, y) => R(x) - R(y) || x - y; for (let i = 1; i < s.length; i++) { const x = s[i]; let j = i; while (j && c(x, s[j - 1]) < 0) { s[j] = s[j - 1]; j--; } s[j] = x; A.step(`Insert ${x} with rank ${R(x)}.`, A.arr('sorted part', s, { range: [0, i], hl: { [j]: 'ok' } }), A.arr('rank', s.map(R), { range: [0, i], hl: { [j]: 'ok' } })); } A.step('Sorted by rank, then by value.', A.arr('Result', s));
}
A.scenario('No repetitions', '6 numbers', () => run([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]));
""",
        ),
        dict(
            name='Counting sort',
            idea='Count the values, write them in the order of arr2, and then the rest in increasing order.',
            approach=r"""
**Buckets for 0 to 1000.** After counting, take the values of `arr2` in order and write all copies. What is left in the counters is written from small to large.

* Time: **O(n + V)** — `V = 1000`, the largest value.
* Space: **O(V)** — the counters, a fixed size.
""",
            code=r"""
class RelativeSortArray {
public:
    std::vector<int> relativeSortArray(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        std::vector<int> count(1001);
        std::vector<int> out(arr1.size());
        for (int x : arr1) ++count[x];
        int at = 0;
        for (int x : arr2)
            for (; count[x] > 0; --count[x]) out[at++] = x;
        for (int x = 0; x <= 1000; ++x)
            for (; count[x] > 0; --count[x]) out[at++] = x;
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); const o = []; A.step('Count the values of arr1.', A.arr('arr1', a), A.arr('arr2', b), A.map('count', c)); b.forEach((x, i) => { const n = c[x]; for (let k = 0; k < n; k++) o.push(x); delete c[x]; A.step(`Write ${n === 1 ? '' : `${n} times `}${x}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.map('count', c), A.arr('result', o, { hl: Object.fromEntries([...Array(n).keys()].map(k => [o.length - 1 - k, 'ok'])) })); }); const r = Object.keys(c).map(Number); r.forEach(x => { for (let k = 0; k < c[x]; k++) o.push(x); }); A.step(r.length ? `The rest in ascending order: ${r.join(', ')}.` : 'Nothing is left.', A.arr('Result', o));
}
A.scenario('Two values not in arr2', '11 numbers', () => run([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]));
A.scenario('No repetitions', '6 numbers', () => run([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]));
""",
        ),
    ],
)
