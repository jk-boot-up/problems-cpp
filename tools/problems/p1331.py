"""1331. Rank Transform of an Array"""

PROBLEM = dict(
    num=1331,
    slug='rank-transform-of-an-array',
    title='Rank Transform of an Array',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Replace each element by its rank: the smallest value has rank 1, larger values have larger ranks, equal values the same, and ranks are as small as possible.

**Example**
```
[40,10,20,30] → [4,1,2,3]
[100,100,100] → [1,1,1]
```

**Constraints**
* `0 <= arr.length <= 10^5`
""",
    test=r"""
static RankTransform solution;

TEST(examples) {
    expectEqual({4, 1, 2, 3}, solution.arrayRankTransform({40, 10, 20, 30}));
    expectEqual({1, 1, 1}, solution.arrayRankTransform({100, 100, 100}));
    expectEqual({5, 3, 4, 2, 8, 6, 7, 1, 3}, solution.arrayRankTransform({37, 12, 28, 9, 100, 56, 80, 5, 12}));
    expectEqual({}, solution.arrayRankTransform({}));
}
""",
    versions=[
        dict(
            name='Count smaller values',
            idea='The rank is one more than the number of different smaller values.',
            approach=r"""
**Direct definition.** For every element, collect all smaller values in a set; its size plus 1 is the rank.

* Time: **O(n²)** — a full scan per element.
* Space: **O(n)** — the set.
""",
            code=r"""
class RankTransform {
public:
    std::vector<int> arrayRankTransform(const std::vector<int>& arr) {
        std::vector<int> out(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i) {
            MyHashSet<int> smaller;
            for (int x : arr)
                if (x < arr[i]) smaller.insert(x);
            out[i] = std::ssize(smaller) + 1;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const o = []; A.step('For each element, count the different smaller values.', A.arr('arr', a)); a.forEach((x, i) => { const s = new Set(a.filter(y => y < x)); o.push(s.size + 1); A.step(`${s.size} different value${s.size === 1 ? ' is' : 's are'} smaller than ${x}: rank ${s.size + 1}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(a.map((y, k) => [k, y < x ? 'sel' : ''])), [i]: 'cur' } }), A.arr('ranks', o)); }); A.step('Done.', A.arr('Result', o));
}
A.scenario('Equal values', '[37,12,28,12]', () => run([37, 12, 28, 12]));
""",
        ),
        dict(
            name='Sort and number the values',
            idea='In a sorted copy, every new value gets the next rank; a map translates the original array.',
            approach=r"""
**Map from value to rank.** Go through a sorted copy. A value that is not in the map yet gets the rank `map.size() + 1`. Then look up each element.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy and the map.
""",
            code=r"""
class RankTransform {
public:
    std::vector<int> arrayRankTransform(const std::vector<int>& arr) {
        std::vector<int> sorted = arr;
        std::sort(sorted.begin(), sorted.end());
        MyHashMap<int, int> rank;
        for (int x : sorted)
            if (!rank.contains(x)) rank[x] = static_cast<int>(rank.size()) + 1;
        std::vector<int> out(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i) out[i] = rank.at(arr[i]);
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), m = {}; A.step('Sort a copy.', A.arr('arr', a), A.arr('sorted', s)); let n = 0; const M = new Map(); s.forEach((x, i) => { const w = !M.has(x); if (w) M.set(x, ++n); A.step(w ? `${x} is new: rank ${n}.` : `${x} already has rank ${M.get(x)}.`, A.arr('sorted', s, { hl: { [i]: w ? 'ok' : 'alt' } }), A.hashTable('rank', M, { hl: x })); }); A.step('Translate every element.', A.arr('arr', a), A.arr('Result', a.map(x => M.get(x))));
}
A.scenario('Different values', '[40,10,20,30]', () => run([40, 10, 20, 30]));
A.scenario('Equal values', '[37,12,28,12]', () => run([37, 12, 28, 12]));
""",
        ),
    ],
)
