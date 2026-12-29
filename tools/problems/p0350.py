"""350. Intersection of Two Arrays II"""

PROBLEM = dict(
    num=350,
    slug='intersection-of-two-arrays-ii',
    title='Intersection of Two Arrays II',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the intersection of `nums1` and `nums2`, where each value appears as many times as it shows in **both** arrays, in any order.

**Example**
```
[1,2,2,1], [2,2] → [2,2],   [4,9,5], [9,4,9,8,4] → [4,9]
```

**Constraints**
* `1 <= length <= 1000`
""",
    test=r"""
static IntersectionOfTwoArraysII solution;

TEST(examples) {
    expectEqual({2, 2}, solution.intersect({1, 2, 2, 1}, {2, 2}));
    std::vector<int> r = solution.intersect({4, 9, 5}, {9, 4, 9, 8, 4});
    std::sort(r.begin(), r.end());
    expectEqual({4, 9}, r);
}
""",
    versions=[
        dict(
            name='Strike out matches',
            idea='Search each number in the other array and mark the place as used.',
            approach=r"""
**Brute force.** Every place of `nums2` can be used only once, so a number appears as often as it occurs in both arrays.

* Time: **O(m · n)** — one search per number.
* Space: **O(n)** — marks for `nums2`, besides the result.
""",
            code=r"""
class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<bool> used(nums2.size());
        std::vector<int> out;
        for (int x : nums1) {
            for (int j = 0; j < std::ssize(nums2); ++j) {
                if (used[j] || nums2[j] != x) continue;
                used[j] = true;
                out.push_back(x);
                break;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const O = [], U = {}; A.step('Search each number of nums1 in nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const j = b.findIndex((y, k) => y === x && !U[k]), o = j >= 0; if (o) { U[j] = 'sel'; O.push(x); } A.step(o ? `${x} found at ${j}: use this place.` : `No unused ${x} is left.`, A.arr('nums1', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: { ...U, ...(o ? { [j]: 'ok' } : {}) } }), A.arr('result', O, { noIdx: true })); }); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two equal numbers', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
A.scenario('One place each', '[2,2,3] and [3,2]', () => run([2, 2, 3], [3, 2]));
""",
        ),
        dict(
            name='Sort and walk together',
            idea='Two pointers move through both sorted arrays.',
            approach=r"""
**Merge pattern.** Equal numbers form a pair, and both pointers move on. Otherwise, the pointer at the smaller number moves. This also fits if the arrays are already sorted or too large for the memory.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(m + n)** — sorted copies.
""",
            code=r"""
class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(std::vector<int> a, std::vector<int> b) {
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        std::vector<int> out;
        for (int i = 0, j = 0; i < std::ssize(a) && j < std::ssize(b);) {
            if (a[i] < b[j]) {
                ++i;
            } else if (a[i] > b[j]) {
                ++j;
            } else {
                out.push_back(a[i]);
                ++i;
                ++j;
            }
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, b) {
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const O = []; let i = 0, j = 0; A.step('Sort both arrays.', A.arr('nums1', a), A.arr('nums2', b)); while (i < a.length && j < b.length) { const x = a[i], y = b[j]; if (x === y) O.push(x); A.step(x === y ? `${x} on both sides: a pair.` : `${Math.min(x, y)} is smaller: move this pointer.`, A.arr('nums1', a, { hl: { [i]: x === y ? 'ok' : x < y ? 'bad' : 'cur' } }), A.arr('nums2', b, { hl: { [j]: x === y ? 'ok' : y < x ? 'bad' : 'cur' } }), A.arr('result', O, { noIdx: true })); if (x <= y) i++; if (y <= x) j++; } A.step('One array is finished.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Pair of equal numbers', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
A.scenario('Different counts', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
""",
        ),
        dict(
            name='Hash map counts',
            idea='Count nums1 in a hash map; each value of nums2 that still has a count left is matched once.',
            approach=r"""
**Counting.** Count `nums1` in a `MyHashMap`. For each value of `nums2` with a positive count, output it and decrement the count.

* Time: **O(m + n)** — linear map operations.
* Space: **O(m)** — the map.
""",
            code=r"""
class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashMap<int, int> count;
        for (int x : nums1) ++count[x];
        std::vector<int> out;
        for (int x : nums2) {
            int c = count.getOrDefault(x, 0);
            if (c > 0) {
                out.push_back(x);
                count[x] = c - 1;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const cnt = new Map(); a.forEach(x => cnt.set(x, (cnt.get(x) || 0) + 1)); const out = [];
  A.step('Count the values of nums1.', A.arr('nums1', a), A.hashTable('counts', cnt));
  b.forEach((x, i) => { const c = cnt.get(x) || 0; if (c) { cnt.set(x, c - 1); out.push(x); } A.step(c ? `${x} still has ${c} copy${c > 1 ? 'ies' : ''} in nums1: match one.` : `No copy of ${x} left in nums1.`, A.arr('nums2', b, { hl: { [i]: c ? 'ok' : 'dim' } }), A.hashTable('counts', cnt, { hl: x }), A.arr('result', out)); });
}
A.scenario('Repeats', 'nums1 = [1,2,2,1], nums2 = [2,2]', () => run([1, 2, 2, 1], [2, 2]));
""",
        ),
    ],
)
