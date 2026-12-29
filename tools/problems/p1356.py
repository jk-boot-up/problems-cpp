"""1356. Sort Integers by The Number of 1 Bits"""

PROBLEM = dict(
    num=1356,
    slug='sort-integers-by-the-number-of-1-bits',
    title='Sort Integers by The Number of 1 Bits',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Sort the numbers by the count of ones in their binary representation; for equal counts, by value.

**Example**
```
[0,1,2,3,4,5,6,7,8] → [0,1,2,4,8,3,5,6,7]
```

**Constraints**
* up to `500` numbers up to `10^4`
""",
    test=r"""
static SortByBits solution;

TEST(examples) {
    expectEqual({0, 1, 2, 4, 8, 3, 5, 6, 7}, solution.sortByBits({0, 1, 2, 3, 4, 5, 6, 7, 8}));
    expectEqual({1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024},
                solution.sortByBits({1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1}));
    expectEqual({10000, 10000}, solution.sortByBits({10000, 10000}));
}
""",
    versions=[
        dict(
            name='Insertion sort with two criteria',
            idea='Move each number to the left as long as its neighbour belongs behind it.',
            approach=r"""
**Own comparison.** `before(a, b)` compares the bit counts first and then the values.

* Time: **O(n²)** — up to `n` moves per number.
* Space: **O(1)** — in place.
""",
            code=r"""
class SortByBits {
public:
    std::vector<int> sortByBits(std::vector<int> arr) {
        for (int i = 1; i < std::ssize(arr); ++i) {
            int x = arr[i], j = i;
            for (; j > 0 && before(x, arr[j - 1]); --j) arr[j] = arr[j - 1];
            arr[j] = x;
        }
        return arr;
    }

private:
    bool before(int a, int b) {
        int bitsA = std::popcount(static_cast<unsigned>(a)), bitsB = std::popcount(static_cast<unsigned>(b));
        return bitsA != bitsB ? bitsA < bitsB : a < b;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice(); const B = x => x.toString(2).split('1').length - 1; const V = h => [A.arr('arr', a, { hl: h }), A.arr('number of ones', a.map(B))]; A.step('Sort by the number of ones, then by value.', V({})); for (let i = 1; i < a.length; i++) { const x = a[i]; let j = i; while (j && (B(x) !== B(a[j - 1]) ? B(x) < B(a[j - 1]) : x < a[j - 1])) { a[j] = a[j - 1]; j--; } a[j] = x; A.step(j === i ? `${x} stays.` : `${x} moves from ${i} to ${j}.`, V({ [j]: 'ok' })); } A.step('Sorted.', A.arr('Result', a));
}
A.scenario('Different counts', '[7,8,3,5,1]', () => run([7, 8, 3, 5, 1]));
""",
        ),
        dict(
            name='One number as the key',
            idea='Put the number of bits in front of the value, so ordinary sorting does both comparisons.',
            approach=r"""
**Combined key.** `bits · 100000 + value` is sorted first by the bits and then by the value, because each value is smaller than 100000. After sorting, `key % 100000` gives the value back. A primitive array needs no comparator.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the keys.
""",
            code=r"""
class SortByBits {
public:
    std::vector<int> sortByBits(const std::vector<int>& arr) {
        std::vector<int> keys(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i)
            keys[i] = std::popcount(static_cast<unsigned>(arr[i])) * 100000 + arr[i];
        std::sort(keys.begin(), keys.end());
        for (int i = 0; i < std::ssize(keys); ++i) keys[i] %= 100000;
        return keys;
    }
};
""",
            trace=r"""
function run(a) {
  const K = [], B = x => x.toString(2).split('1').length - 1; A.step('The numbers in binary.', A.arr('arr', a), A.arr('in binary', a.map(x => x.toString(2)))); a.forEach((x, i) => { K.push(B(x) * 100000 + x); A.step(`${x} has ${B(x)} one${B(x) === 1 ? '' : 's'}: key ${K[i]}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('keys', K, { hl: { [i]: 'ok' } })); }); K.sort((x, y) => x - y); A.step('Sort the keys.', A.arr('keys', K)); A.step('Remove the bit counts from the keys.', A.arr('Result', K.map(x => x % 100000)));
}
A.scenario('Different counts', '[7,8,3,5,1]', () => run([7, 8, 3, 5, 1]));
A.scenario('Equal counts', '[16,2,8,4]', () => run([16, 2, 8, 4]));
""",
        ),
    ],
)
