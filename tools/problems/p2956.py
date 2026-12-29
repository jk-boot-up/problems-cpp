"""2956. Find Common Elements Between Two Arrays"""

PROBLEM = dict(
    num=2956,
    slug='find-common-elements-between-two-arrays',
    title='Find Common Elements Between Two Arrays',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return `[a, b]`: `a` is the number of indices in `nums1` whose value occurs in `nums2`, `b` the number of indices in `nums2` whose value occurs in `nums1`.

**Example**
```
[2,3,2], [1,2]             → [2,1]
[4,3,2,3,1], [2,2,5,2,3,6] → [3,4]
[3,4,2,3], [1,5]           → [0,0]
```

**Constraints**
* lengths and values from 1 to 100
""",
    test=r"""
static CommonElements solution;

TEST(examples) {
    expectEqual({2, 1}, solution.findIntersectionValues({2, 3, 2}, {1, 2}));
    expectEqual({3, 4}, solution.findIntersectionValues({4, 3, 2, 3, 1}, {2, 2, 5, 2, 3, 6}));
    expectEqual({0, 0}, solution.findIntersectionValues({3, 4, 2, 3}, {1, 5}));
}
""",
    versions=[
        dict(
            name='Search in the other array',
            idea='For each element, look through the other array.',
            approach=r"""
**Brute force.** One helper, called in both directions.

* Time: **O(n · m)** — a search per element.
* Space: **O(1)**
""",
            code=r"""
class CommonElements {
public:
    std::vector<int> findIntersectionValues(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        return {found(nums1, nums2), found(nums2, nums1)};
    }

private:
    int found(const std::vector<int>& a, const std::vector<int>& b) {
        int count = 0;
        for (int x : a) {
            int i = 0;
            while (i < std::ssize(b) && b[i] != x) ++i;
            if (i < std::ssize(b)) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  const R = [0, 0]; A.step('Search in both directions.', A.arr('nums1', a), A.arr('nums2', b)); [[a, b], [b, a]].forEach(([p, q], k) => p.forEach((x, i) => { const j = q.indexOf(x); if (j >= 0) R[k]++; A.step(`Search ${x} in nums${2 - k}: ${j < 0 ? 'not found' : `found at index ${j}`}.`, A.arr(`nums${k + 1}`, p, { hl: { [i]: 'cur' } }), A.arr(`nums${2 - k}`, q, { hl: { [j]: 'ok' } }), A.vars({ a: R[0], b: R[1] })); })); A.step('Both counts are complete.', A.arr('Result', R));
}
A.scenario('Short arrays', '[2,3,2] and [1,2]', () => run([2, 3, 2], [1, 2]));
""",
        ),
        dict(
            name='Mark the values',
            idea='Two sets of marks answer "does it occur in the other array" in constant time.',
            approach=r"""
**Count indices, not values.** Mark all values of both arrays first, then go through each array and test the marks of the other. Repeated values count for each index.

* Time: **O(n + m)** — two passes per array.
* Space: **O(1)** — 101 marks per array.
""",
            code=r"""
class CommonElements {
public:
    std::vector<int> findIntersectionValues(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<bool> in1(101);
        std::vector<bool> in2(101);
        for (int x : nums1) in1[x] = true;
        for (int x : nums2) in2[x] = true;
        int a = 0, b = 0;
        for (int x : nums1)
            if (in2[x]) ++a;
        for (int x : nums2)
            if (in1[x]) ++b;
        return {a, b};
    }
};
""",
            trace=r"""
function run(a, b) {
  const P = new Set(a), Q = new Set(b); let x = 0, y = 0; A.step('Mark the values of both arrays.', A.hashTable('in nums1', P), A.hashTable('in nums2', Q)); a.forEach((v, i) => { const o = Q.has(v); if (o) x++; A.step(`nums1: ${v} ${o ? 'occurs' : 'does not occur'} in nums2.`, A.arr('nums1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('in nums2', Q, { hl: v }), A.vars({ a: x, b: y })); }); b.forEach((v, i) => { const o = P.has(v); if (o) y++; A.step(`nums2: ${v} ${o ? 'occurs' : 'does not occur'} in nums1.`, A.arr('nums2', b, { hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('in nums1', P, { hl: v }), A.vars({ a: x, b: y })); }); A.step('Both counts are complete.', A.arr('Result', [x, y]));
}
A.scenario('Repeated values', '[4,3,2,3,1] and [2,2,5,2,3,6]', () => run([4, 3, 2, 3, 1], [2, 2, 5, 2, 3, 6]));
A.scenario('Nothing in common', '[3,4,2,3] and [1,5]', () => run([3, 4, 2, 3], [1, 5]));
""",
        ),
    ],
)
