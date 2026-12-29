"""217. Contains Duplicate"""

PROBLEM = dict(
    num=217,
    slug='contains-duplicate',
    title='Contains Duplicate',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return `true` if any value appears **at least twice** in `nums`, and `false` if every element is distinct.

**Example**
```
[1,2,3,1] → true,   [1,2,3,4] → false,   [1,1,1,3,3,4,3,2,4,2] → true
```

**Constraints**
* `1 <= nums.length <= 10^5`; `-10^9 <= nums[i] <= 10^9`
""",
    test=r"""
static ContainsDuplicate solution;

TEST(examples) {
    expectTrue(solution.containsDuplicate({1, 2, 3, 1}));
    expectFalse(solution.containsDuplicate({1, 2, 3, 4}));
    expectTrue(solution.containsDuplicate({1, 1, 1, 3, 3, 4, 3, 2, 4, 2}));
}

TEST(single) { expectFalse(solution.containsDuplicate({7})); }
""",
    versions=[
        dict(
            name='Sort and compare neighbours',
            idea='After sorting, equal values are adjacent.',
            approach=r"""
**Sort.** Sort a copy and check whether any two neighbours are equal.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class ContainsDuplicate {
public:
    bool containsDuplicate(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        for (int i = 1; i < std::ssize(a); ++i) {
            if (a[i] == a[i - 1]) return true;
        }
        return false;
    }
};
""",
            tc='nlogn',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y);
  A.step('Sort the values.', A.arr('nums', a), A.arr('sorted', s));
  for (let i = 1; i < s.length; i++) {
    if (s[i] === s[i - 1]) { A.step(`Neighbours ${s[i - 1]} and ${s[i]} are equal.`, A.arr('sorted', s, { hl: { [i - 1]: 'bad', [i]: 'bad' } }), A.text('Result', 'true', 'ok')); return; }
    A.step(`${s[i - 1]} ≠ ${s[i]}.`, A.arr('sorted', s, { hl: { [i - 1]: 'sel', [i]: 'cur' } }));
  }
  A.step('No equal neighbours.', A.text('Result', 'false', 'bad'));
}
A.scenario('Has a duplicate', 'nums = [1,2,3,1]', () => run([1, 2, 3, 1]));
""",
        ),
        dict(
            name='Hash set',
            idea='Add values to a hash set; the first value that is already there is a duplicate.',
            approach=r"""
**Seen set.** `MyHashSet.add` returns `false` when the value is already present: that is a duplicate.

* Time: **O(n)** — one pass with O(1) average set operations.
* Space: **O(n)** — the set.
""",
            code=r"""
class ContainsDuplicate {
public:
    bool containsDuplicate(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (!seen.insert(x)) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a) {
  const seen = new Set();
  A.step('Put each value in a hash set. A value that is already there is a duplicate.', A.arr('nums', a), A.hashTable('seen', seen));
  for (let i = 0; i < a.length; i++) {
    if (seen.has(a[i])) { A.step(`${a[i]} is already in the set. Duplicate found.`, A.arr('nums', a, { hl: { [i]: 'bad', [a.indexOf(a[i])]: 'bad' } }), A.hashTable('seen', seen, { hl: a[i] }), A.text('Result', 'true', 'ok')); return; }
    seen.add(a[i]);
    A.step(`${a[i]} is new. Add it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('seen', seen, { hl: a[i] }));
  }
  A.step('Every value was new, so there is no duplicate.', A.text('Result', 'false', 'bad'));
}
A.scenario('Has a duplicate', 'nums = [1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('All distinct', 'nums = [1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
