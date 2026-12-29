"""349. Intersection of Two Arrays"""

PROBLEM = dict(
    num=349,
    slug='intersection-of-two-arrays',
    title='Intersection of Two Arrays',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the distinct values present in both `nums1` and `nums2`, in any order.

**Example**
```
[1,2,2,1], [2,2] → [2],   [4,9,5], [9,4,9,8,4] → [9,4]
```

**Constraints**
* `1 <= length <= 1000`
""",
    test=r"""
static IntersectionOfTwoArrays solution;

static std::set<int> set(const std::vector<int>& a) {
    std::set<int> s;
    for (int x : a) s.insert(x);
    return s;
}

TEST(examples) {
    expectEqual({2}, solution.intersection({1, 2, 2, 1}, {2, 2}));
    expectEqual(std::set<int>{4, 9}, set(solution.intersection({4, 9, 5}, {9, 4, 9, 8, 4})));
}
""",
    versions=[
        dict(
            name='Compare everything',
            idea='Search each number of the first array in the second and skip repeated results.',
            approach=r"""
**Brute force.** Before adding a number, check that it is not in the result yet.

* Time: **O(m · n)** — one search per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class IntersectionOfTwoArrays {
public:
    std::vector<int> intersection(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> out;
        for (int x : nums1)
            if (!contains(out, x) && contains(nums2, x)) out.push_back(x);
        return out;
    }

private:
    bool contains(const std::vector<int>& a, int x) { return std::find(a.begin(), a.end(), x) != a.end(); }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  const O = []; A.step('Search each number of nums1 in nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const k = O.includes(x), j = b.indexOf(x), o = !k && j >= 0; if (o) O.push(x); A.step(k ? `${x} is already in the result.` : o ? `${x} is in nums2 at ${j}.` : `${x} is not in nums2.`, A.arr('nums1', a, { hl: { [i]: k ? 'alt' : o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: o ? { [j]: 'ok' } : {} }), A.arr('result', O, { noIdx: true })); }); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Repeated numbers', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
A.scenario('Same number again', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
""",
        ),
        dict(
            name='Sort and walk together',
            idea='Two pointers move through both sorted arrays.',
            approach=r"""
**Merge pattern.** The smaller number cannot be in the other array any more, so its pointer moves on. Equal numbers are a hit; it counts only if it differs from the last result.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(m + n)** — sorted copies.
""",
            code=r"""
class IntersectionOfTwoArrays {
public:
    std::vector<int> intersection(std::vector<int> a, std::vector<int> b) {
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        std::vector<int> out;
        for (int i = 0, j = 0; i < std::ssize(a) && j < std::ssize(b);) {
            if (a[i] < b[j]) {
                ++i;
            } else if (a[i] > b[j]) {
                ++j;
            } else {
                if (out.empty() || out.back() != a[i]) out.push_back(a[i]);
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
  a = a.slice().sort((x, y) => x - y); b = b.slice().sort((x, y) => x - y); const O = []; let i = 0, j = 0; A.step('Sort both arrays.', A.arr('nums1', a), A.arr('nums2', b)); while (i < a.length && j < b.length) { const x = a[i], y = b[j], e = x === y, n = e && O.at(-1) !== x; if (n) O.push(x); A.step(e ? `${x} on both sides${n ? '' : ', but it is known'}.` : `${Math.min(x, y)} is smaller: move this pointer.`, A.arr('nums1', a, { hl: { [i]: e ? 'ok' : x < y ? 'bad' : 'cur' } }), A.arr('nums2', b, { hl: { [j]: e ? 'ok' : y < x ? 'bad' : 'cur' } }), A.arr('result', O, { noIdx: true })); if (x <= y) i++; if (y <= x) j++; } A.step('One array is finished.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Repeated numbers', '[4,9,5] and [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
A.scenario('One common number', '[1,2,2,1] and [2,2]', () => run([1, 2, 2, 1], [2, 2]));
""",
        ),
        dict(
            name='Hash sets',
            idea="Put one array in a hash set; collect the other's values that are in it, each once.",
            approach=r"""
**Set membership.** Load `nums1` into a `MyHashSet`. For each value of `nums2`, if `remove` succeeds, it is common and reported once.

* Time: **O(m + n)** — linear set operations.
* Space: **O(m)** — the set.
""",
            code=r"""
class IntersectionOfTwoArrays {
public:
    std::vector<int> intersection(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashSet<int> set;
        for (int x : nums1) set.insert(x);
        std::vector<int> out;
        for (int x : nums2) {
            if (set.erase(x)) out.push_back(x);
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const s = new Set(a), out = [];
  A.step('Put nums1 into a hash set.', A.arr('nums1', a), A.hashTable('set', s));
  b.forEach((x, i) => { const hit = s.delete(x); if (hit) out.push(x); A.step(hit ? `${x} is in the set: report it and remove it so it is not reported twice.` : `${x} is ${out.includes(x) ? 'already reported' : 'not in nums1'}.`, A.arr('nums2', b, { hl: { [i]: hit ? 'ok' : 'dim' } }), A.hashTable('set', s), A.arr('result', out)); });
}
A.scenario('Repeated values', 'nums1 = [4,9,5], nums2 = [9,4,9,8,4]', () => run([4, 9, 5], [9, 4, 9, 8, 4]));
""",
        ),
    ],
)
