"""1207. Unique Number of Occurrences"""

PROBLEM = dict(
    num=1207,
    slug='unique-number-of-occurrences',
    title='Unique Number of Occurrences',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return `true` if the number of occurrences of each value in `arr` is unique.

**Example**
```
[1,2,2,1,1,3] → true (counts 3, 2, 1),   [1,2] → false
```

**Constraints**
* `1 <= arr.length <= 1000`
""",
    test=r"""
static UniqueOccurrences solution;

TEST(examples) {
    expectTrue(solution.uniqueOccurrences({1, 2, 2, 1, 1, 3}));
    expectFalse(solution.uniqueOccurrences({1, 2}));
    expectTrue(solution.uniqueOccurrences({-3, 0, 1, -3, 1, 1, 1, -3, 10, 0}));
}
""",
    versions=[
        dict(
            name='Sort twice',
            idea='Sort the numbers to get the counts, then sort the counts.',
            approach=r"""
**Without hashing.** Equal numbers stand side by side after sorting, so their number is easy to read. After sorting the counts, equal counts are neighbours, too.

* Time: **O(n log n)** — two sorts.
* Space: **O(n)** — the counts.
""",
            code=r"""
class UniqueOccurrences {
public:
    bool uniqueOccurrences(std::vector<int> arr) {
        std::sort(arr.begin(), arr.end());
        std::vector<int> counts(arr.size());
        int groups = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            if (i > 0 && arr[i] != arr[i - 1]) ++groups;
            ++counts[groups];
        }
        std::sort(counts.begin(), counts.begin() + groups + 1);
        for (int i = 1; i <= groups; ++i)
            if (counts[i] == counts[i - 1]) return false;
        return true;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  A.step('Sort the numbers.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); const C = []; let i = 0; while (i < a.length) { let j = i; while (j < a.length && a[j] === a[i]) j++; C.push(j - i); A.step(`${a[i]} occurs ${j - i === 1 ? 'once' : `${j - i} times`}.`, A.arr('sorted', a, { range: [i, j - 1] }), A.arr('counts', C, { hl: { [C.length - 1]: 'cur' } })); i = j; } C.sort((x, y) => x - y); A.step('Sort the counts.', A.arr('counts', C)); for (let k = 1; k < C.length; k++) { const e = C[k] === C[k - 1]; A.step(e ? `${C[k]} occurs twice.` : `${C[k - 1]} and ${C[k]} are different.`, A.arr('counts', C, { hl: { [k - 1]: e ? 'bad' : 'ok', [k]: e ? 'bad' : 'ok' } })); if (e) { A.step('Not unique.', A.text('Result', false, 'bad')); return; } } A.step('All counts are different.', A.text('Result', true, 'ok'));
}
A.scenario('Unique counts', '[1,2,2,1,1,3]', () => run([1, 2, 2, 1, 1, 3]));
A.scenario('Repeated count', '[4,5,4,6,5]', () => run([4, 5, 4, 6, 5]));
""",
        ),
        dict(
            name='Counts + set of counts',
            idea='Count each value, then check that no two values share the same count.',
            approach=r"""
**Two hash structures.** Count with `MyHashMap`; add every count to a `MyHashSet`; a failed add means two values share a count.

* Time: **O(n)** — linear.
* Space: **O(n)** — map and set.
""",
            code=r"""
class UniqueOccurrences {
public:
    bool uniqueOccurrences(const std::vector<int>& arr) {
        MyHashMap<int, int> count;
        for (int x : arr) ++count[x];
        MyHashSet<int> seen;
        for (int c : count.values()) {
            if (!seen.insert(c)) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  const cnt = new Map(); a.forEach(x => cnt.set(x, (cnt.get(x) || 0) + 1));
  A.step('Count each value.', A.arr('arr', a), A.hashTable('value → count', cnt));
  const seen = new Set();
  for (const [v, c] of cnt) { if (seen.has(c)) { A.step(`${v} also appears ${c} time${c > 1 ? 's' : ''}: counts are not unique.`, A.hashTable('counts seen', seen, { hl: c }), A.text('Result', 'false', 'bad')); return; } seen.add(c); A.step(`${v} appears ${c} time${c > 1 ? 's' : ''}: a new count.`, A.hashTable('counts seen', seen, { hl: c })); }
  A.step('All counts are different.', A.text('Result', 'true', 'ok'));
}
A.scenario('Unique counts', 'arr = [1,2,2,1,1,3]', () => run([1, 2, 2, 1, 1, 3]));
A.scenario('Repeated count', 'arr = [1,2]', () => run([1, 2]));
""",
        ),
    ],
)
