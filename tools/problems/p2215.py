"""2215. Find the Difference of Two Arrays"""

PROBLEM = dict(
    num=2215,
    slug='find-the-difference-of-two-arrays',
    title='Find the Difference of Two Arrays',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return `[a, b]` where `a` holds the distinct values of `nums1` not in `nums2`, and `b` the distinct values of `nums2` not in `nums1`
(any order).

**Example**
```
nums1 = [1,2,3], nums2 = [2,4,6] → [[1,3],[4,6]]
```

**Constraints**
* `1 <= nums1.length, nums2.length <= 1000`
""",
    test=r"""
static DifferenceOfTwoArrays solution;

TEST(examples) {
    std::vector<std::vector<int>> r = solution.findDifference({1, 2, 3}, {2, 4, 6});
    expectEqual(std::set<int>{1, 3}, asSet(r[0]));
    expectEqual(std::set<int>{4, 6}, asSet(r[1]));
    std::vector<std::vector<int>> s = solution.findDifference({1, 2, 3, 3}, {1, 1, 2, 2});
    expectEqual({3}, s[0]);
    expectEqual({}, s[1]);
}
""",
    versions=[
        dict(
            name='Search in the other array',
            idea='Test each number by going through the other array.',
            approach=r"""
**Brute force.** A number may occur several times, so it is added only if the result does not contain it yet.

* Time: **O(m · n + m² + n²)** — searches in the other array and in the result.
* Space: **O(m + n)** — the result.
""",
            code=r"""
class DifferenceOfTwoArrays {
public:
    std::vector<std::vector<int>> findDifference(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        return {onlyIn(nums1, nums2), onlyIn(nums2, nums1)};
    }

private:
    std::vector<int> onlyIn(const std::vector<int>& a, const std::vector<int>& b) {
        std::vector<int> out;
        for (int x : a) {
            bool found = std::find(out.begin(), out.end(), x) != out.end();
            for (int y : b)
                if (y == x) found = true;
            if (!found) out.push_back(x);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(p, q) {
  const R = []; A.step('Compare both arrays in both directions.', A.arr('nums1', p), A.arr('nums2', q)); [[p, q, 'nums1', 'nums2'], [q, p, 'nums2', 'nums1']].forEach(([a, b, s, t]) => { const O = []; a.forEach((x, i) => { const j = b.indexOf(x), d = O.includes(x); if (j < 0 && !d) O.push(x); A.step(j >= 0 ? `${x} is also in ${t}.` : d ? `${x} was already added.` : `${x} is only in ${s}.`, A.arr(s, a, { hl: { [i]: j < 0 && !d ? 'ok' : 'cur' } }), A.arr(t, b, { hl: j < 0 ? {} : { [j]: 'bad' } }), A.arr(`only in ${s}`, O, { noIdx: true })); }); R.push(O); }); A.step('Done.', A.arr('only in nums1', R[0], { noIdx: true }), A.arr('only in nums2', R[1], { noIdx: true }));
}
A.scenario('Different numbers', '[1,2,3] and [2,4,6]', () => run([1, 2, 3], [2, 4, 6]));
A.scenario('Repeated numbers', '[1,2,3,3] and [1,1,2,2]', () => run([1, 2, 3, 3], [1, 1, 2, 2]));
""",
        ),
        dict(
            name='Two hash sets',
            idea='Put each array in a hash set; keep the distinct values missing from the other set.',
            approach=r"""
**Sets.** Build `MyHashSet`s of both arrays, then collect each set's values that the other lacks.

* Time: **O(m + n)** — linear set operations.
* Space: **O(m + n)** — the sets.
""",
            code=r"""
class DifferenceOfTwoArrays {
public:
    std::vector<std::vector<int>> findDifference(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashSet<int> a;
        MyHashSet<int> b;
        for (int x : nums1) a.insert(x);
        for (int x : nums2) b.insert(x);
        std::vector<int> onlyA;
        std::vector<int> onlyB;
        for (int x : a)
            if (!b.contains(x)) onlyA.push_back(x);
        for (int x : b)
            if (!a.contains(x)) onlyB.push_back(x);
        return {onlyA, onlyB};
    }
};
""",
            trace=r"""
function run(x, y) {
  const a = new Set(x), b = new Set(y);
  A.step('Put both arrays into hash sets (duplicates collapse).', A.hashTable('set 1', a), A.hashTable('set 2', b));
  const oa = [...a].filter(v => !b.has(v)), ob = [...b].filter(v => !a.has(v));
  A.step(`Values only in nums1: [${oa}]. Values only in nums2: [${ob}].`, A.arr('nums1', x, { hl: Object.fromEntries(x.map((v, i) => [i, b.has(v) ? 'dim' : 'ok'])) }), A.arr('nums2', y, { hl: Object.fromEntries(y.map((v, i) => [i, a.has(v) ? 'dim' : 'ok'])) }), A.text('Result', JSON.stringify([oa, ob]), 'ok'));
}
A.scenario('Classic', 'nums1 = [1,2,3], nums2 = [2,4,6]', () => run([1, 2, 3], [2, 4, 6]));
""",
        ),
    ],
)
