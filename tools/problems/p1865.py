"""1865. Finding Pairs With a Certain Sum"""

PROBLEM = dict(
    num=1865,
    slug='finding-pairs-with-a-certain-sum',
    title='Finding Pairs With a Certain Sum',
    diff='Medium',
    topic='Design',
    spec=r"""
`add(index, val)` increases `nums2[index]` by `val`. `count(tot)` returns the number of pairs `(i, j)` with `nums1[i] + nums2[j] == tot`.

**Example**
```
nums1 = [1,1,2,2,2,3], nums2 = [1,4,5,2,5,4]
count(7) → 8, add(3,2), count(8) → 2, count(4) → 1
```

**Constraints**
* `nums1` up to `1000`, `nums2` up to `10^5` elements; up to `1000` calls of each method
""",
    test=r"""
TEST(examples) {
    FindSumPairs p({1, 1, 2, 2, 2, 3}, {1, 4, 5, 2, 5, 4});
    expectEqual(8, p.count(7));
    p.add(3, 2);
    expectEqual(2, p.count(8));
    expectEqual(1, p.count(4));
    p.add(0, 1);
    p.add(1, 1);
    expectEqual(11, p.count(7));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Store only the arrays and count pairs directly.',
            approach=r"""
**Brute force.** `add` changes one element; `count` tests every pair.

* Time: **O(m · n)** — per `count`; `add` takes O(1).
* Space: **O(1)** — besides the given arrays.
""",
            code=r"""
class FindSumPairs {
    std::vector<int> nums1;
    std::vector<int> nums2;

public:
    FindSumPairs(const std::vector<int>& nums1, std::vector<int> nums2) : nums1(nums1), nums2(nums2) {}

    void add(int index, int val) { nums2[index] += val; }

    int count(int tot) {
        int pairs = 0;
        for (int x : nums1)
            for (int y : nums2)
                if (x + y == tot) ++pairs;
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b, O) {
  b = b.slice(); A.step('Keep both arrays as they are.', A.arr('nums1', a), A.arr('nums2', b)); for (const [o, x, y] of O) { if (o === 'add') { b[x] += y; A.step(`add(${x}, ${y}).`, A.arr('nums1', a), A.arr('nums2', b, { hl: { [x]: 'cur' } })); } else { let s = 0; const h = {}; const G = a.map((p, i) => b.map((q, j) => { if (p + q === x) { s++; h[`${i},${j}`] = 'ok'; } return p + q; })); A.step(`count(${x}): compute all sums, ${s} fit.`, A.arr('nums1', a), A.arr('nums2', b), A.grid('sums', G, { hl: h }), A.text('Result', s, 'ok')); } }
}
A.scenario('Small arrays', '4 calls', () => run([5, 8], [2, 2, 1], [['count', 10], ['add', 2, 1], ['count', 10], ['count', 7]]));
""",
        ),
        dict(
            name='Count the values of the larger array',
            idea='Only nums2 changes, so keep its value counts and go through the short nums1.',
            approach=r"""
**Use the different sizes.** A hash map counts the values of `nums2`. `add` lowers the count of the old value and raises that of the new one. `count` looks up `tot - x` for each `x` of the short array.

* Time: **O(m)** — per `count`, with `m` elements in `nums1`; `add` takes O(1).
* Space: **O(n)** — the counts of `nums2`.
""",
            code=r"""
class FindSumPairs {
    std::vector<int> nums1;
    std::vector<int> nums2;
    MyHashMap<int, int> count_;

public:
    FindSumPairs(const std::vector<int>& nums1, std::vector<int> nums2) : nums1(nums1), nums2(nums2) {
        for (int x : nums2) ++count_[x];
    }

    void add(int index, int val) {
        --count_[nums2[index]];
        nums2[index] += val;
        ++count_[nums2[index]];
    }

    int count(int tot) {
        int pairs = 0;
        for (int x : nums1) pairs += count_.getOrDefault(tot - x, 0);
        return pairs;
    }
};
""",
            trace=r"""
function run(a, b, O) {
  b = b.slice(); const C = () => { const c = {}; b.forEach(x => (c[x] = (c[x] || 0) + 1)); return c; }; A.step('Count the values of nums2.', A.arr('nums1', a), A.arr('nums2', b), A.map('count', C())); for (const [o, x, y] of O) { if (o === 'add') { const z = b[x]; b[x] += y; A.step(`add(${x}, ${y}): ${z} becomes ${b[x]}, change two counts.`, A.arr('nums2', b, { hl: { [x]: 'cur' } }), A.map('count', C(), { hl: b[x] })); } else { const c = C(), v = a.map(q => c[x - q] || 0), s = v.reduce((p, q) => p + q); A.step(`count(${x}): look up ${x} minus each element.`, A.arr('nums1', a), A.arr('partner', a.map(q => x - q)), A.arr('found', v, { hl: Object.fromEntries(v.map((q, i) => [i, q ? 'ok' : ''])) }), A.map('count', c)); A.step(`${s} pair${s === 1 ? '' : 's'} with the sum ${x}.`, A.arr('found', v), A.text('Result', s, 'ok')); } }
}
A.scenario('Count and change', '4 calls', () => run([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4], [['count', 7], ['add', 3, 2], ['count', 8], ['count', 4]]));
A.scenario('Small arrays', '4 calls', () => run([5, 8], [2, 2, 1], [['count', 10], ['add', 2, 1], ['count', 10], ['count', 7]]));
""",
        ),
    ],
)
