"""1481. Least Number of Unique Integers after K Removals"""

PROBLEM = dict(
    num=1481,
    slug='least-number-of-unique-integers-after-k-removals',
    title='Least Number of Unique Integers after K Removals',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Remove exactly `k` elements from `arr`. Return the smallest possible number of different values that remain.

**Example**
```
[5,5,4], k = 1         → 1
[4,3,1,1,3,3,2], k = 3 → 2
```

**Constraints**
* `1 <= arr.length <= 10^5`, `0 <= k <= arr.length`
""",
    test=r"""
static LeastUniqueIntegers solution;

TEST(examples) {
    expectEqual(1, solution.findLeastNumOfUniqueInts({5, 5, 4}, 1));
    expectEqual(2, solution.findLeastNumOfUniqueInts({4, 3, 1, 1, 3, 3, 2}, 3));
    expectEqual(0, solution.findLeastNumOfUniqueInts({1, 1}, 2));
    expectEqual(3, solution.findLeastNumOfUniqueInts({1, 2, 3}, 0));
}
""",
    versions=[
        dict(
            name='Sort the counts',
            idea='Sort the frequencies and remove the smallest ones as long as possible.',
            approach=r"""
**Greedy.** Subtract the counts from `k` in increasing order. The first one that does not fit ends the process.

* Time: **O(n log n)** — sorting the counts.
* Space: **O(n)** — map and list.
""",
            code=r"""
class LeastUniqueIntegers {
public:
    int findLeastNumOfUniqueInts(const std::vector<int>& arr, int k) {
        MyHashMap<int, int> count;
        for (int x : arr) ++count[x];
        std::vector<int> counts;
        for (int f : count.values()) counts.push_back(f);
        std::sort(counts.begin(), counts.end());
        int gone = 0;
        while (gone < std::ssize(counts) && counts[gone] <= k) k -= counts[gone++];
        return std::ssize(counts) - gone;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('Count each value.', A.arr('arr', a), A.map('count', c)); const s = Object.entries(c).sort((x, y) => x[1] - y[1]), L = s.map(x => `${x[0]}: ${x[1]}×`); A.step('Sort by frequency.', A.arr('counts', L, { noIdx: true })); let g = 0; for (; g < s.length; g++) { const ok = s[g][1] <= k; A.step(ok ? `Remove all ${s[g][1]} copies of ${s[g][0]}.` : `${s[g][0]} occurs ${s[g][1]} times, but only ${k} removal${k === 1 ? ' is' : 's are'} left.`, A.arr('counts', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(g).keys()].map(i => [i, 'sel'])), [g]: ok ? 'ok' : 'bad' } }), A.vars({ 'removals left': ok ? k - s[g][1] : k })); if (!ok) break; k -= s[g][1]; } A.step(`${s.length - g} different values remain.`, A.text('Result', s.length - g, 'ok'));
}
A.scenario('Two rare values', 'k = 3', () => run([4, 3, 1, 1, 3, 3, 2], 3));
""",
        ),
        dict(
            name='Remove rare values first, with buckets',
            idea='A value disappears only when all its copies are removed, so start with the smallest counts.',
            approach=r"""
**Counting sort of the counts.** Count each value, then count how many values have each frequency. Go through the frequencies from 1 upwards: with `k` removals left, `min(k / f, values with f)` values can be removed completely.

* Time: **O(n)** — frequencies are at most `n`, so no sorting is needed.
* Space: **O(n)** — map and buckets.
""",
            code=r"""
class LeastUniqueIntegers {
public:
    int findLeastNumOfUniqueInts(const std::vector<int>& arr, int k) {
        MyHashMap<int, int> count;
        for (int x : arr) ++count[x];
        std::vector<int> values(arr.size() + 1);  // values[f]: how many values occur f times
        for (int f : count.values()) ++values[f];
        int left = std::ssize(count);
        for (int f = 1; f <= k; ++f) {
            int gone = std::min(k / f, values[f]);
            left -= gone;
            k -= gone * f;
        }
        return left;
    }
};
""",
            trace=r"""
function run(a, k) {
  const c = {}; a.forEach(x => (c[x] = (c[x] || 0) + 1)); const m = Math.max(...Object.values(c)), b = new Array(m + 1).fill(0); A.step(`Remove ${k} elements.`, A.arr('arr', a)); Object.values(c).forEach(f => b[f]++); let l = Object.keys(c).length; A.step('Count each value.', A.arr('arr', a), A.map('count', c)); A.step('Count how many values have each frequency.', A.map('count', c), A.arr('values per frequency', b), A.vars({ different: l })); for (let f = 1; f <= m; f++) { if (f > k) { A.step(`${k} removal${k === 1 ? '' : 's'} left: not enough for a value that occurs ${f} times.`, A.arr('values per frequency', b, { hl: { [f]: 'bad' } }), A.vars({ different: l })); break; } const g = Math.min(Math.floor(k / f), b[f]); l -= g; k -= g * f; A.step(b[f] ? `Frequency ${f}: remove ${g} of ${b[f]} value${b[f] > 1 ? 's' : ''} completely. ${k} removals left.` : `No value occurs ${f} times.`, A.arr('values per frequency', b, { hl: { [f]: 'ok' } }), A.vars({ different: l })); } A.step(`${l} different values remain.`, A.text('Result', l, 'ok'));
}
A.scenario('Two rare values', 'k = 3', () => run([4, 3, 1, 1, 3, 3, 2], 3));
A.scenario('Not enough removals', 'k = 2', () => run([5, 5, 5, 6, 6, 6, 7], 2));
""",
        ),
    ],
)
