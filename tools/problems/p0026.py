"""26. Remove Duplicates from Sorted Array"""

PROBLEM = dict(
    num=26,
    slug='remove-duplicates-from-sorted-array',
    title='Remove Duplicates from Sorted Array',
    diff='Easy',
    topic='Array / String',
    spec=r"""
`nums` is sorted in non-decreasing order. Remove the duplicates **in place** so each distinct value appears once, keeping
their relative order. Return `k`, the number of distinct values; the first `k` slots of `nums` must hold them.

**Example 1**
```
Input:  nums = [1,1,2]
Output: 2, nums = [1,2,_]
```

**Example 2**
```
Input:  nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
* `-100 <= nums[i] <= 100`, sorted non-decreasing
""",
    test=r"""
static RemoveDuplicates solution;

TEST(example1) {
    std::vector<int> nums = {1, 1, 2};
    int k = solution.removeDuplicates(nums);
    expectEqual({1, 2}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(example2) {
    std::vector<int> nums = {0, 0, 1, 1, 1, 2, 2, 3, 3, 4};
    int k = solution.removeDuplicates(nums);
    expectEqual({0, 1, 2, 3, 4}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(singleElement) { expectEqual(1, solution.removeDuplicates(lvalue(std::vector<int>{5}))); }

TEST(allSame) {
    std::vector<int> nums = {2, 2, 2, 2};
    expectEqual(1, solution.removeDuplicates(nums));
}
""",
    versions=[
        dict(
            name='Sorted set',
            idea='Collect the different numbers in a set and write them back.',
            approach=r"""
**Use a collection.** A `std::set` removes duplicates and keeps the order. It does not use that the input is already sorted.

* Time: **O(n log n)** — `n` insertions.
* Space: **O(n)** — the set.
""",
            code=r"""
class RemoveDuplicates {
public:
    int removeDuplicates(std::vector<int>& nums) {
        std::set<int> unique;
        for (int x : nums) unique.insert(x);
        int k = 0;
        for (int x : unique) nums[k++] = x;
        return k;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const U = []; A.step('Collect the different numbers.', A.arr('nums', a), A.arr('set', U, { noIdx: true })); a.forEach((x, i) => { const n = !U.includes(x); if (n) U.push(x); A.step(n ? `${x} is new.` : `${x} is already in the set.`, A.arr('nums', a, { hl: { [i]: n ? 'ok' : 'bad' } }), A.arr('set', U, { noIdx: true })); }); const R = a.slice(); U.forEach((x, i) => (R[i] = x)); A.step('Write the set to the beginning of the array.', A.arr('nums', R, { hl: Object.fromEntries(U.map((_, i) => [i, 'ok'])) })); A.step(`${U.length} different numbers.`, A.text('Result', U.length, 'ok'));
}
A.scenario('Runs of duplicates', '[0,0,1,1,1,2,2,3]', () => run([0, 0, 1, 1, 1, 2, 2, 3]));
A.scenario('Already unique', '[1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='Two pointers',
            idea='In a sorted array, a value is new exactly when it differs from the last value we kept.',
            approach=r"""
**Two pointers.** `k` is the length of the unique prefix (starts at 1). For each `i` from 1, if `nums[i] != nums[k-1]` it is a
new value, so write it to `nums[k]` and grow `k`.

* Time: **O(n)** — each element is looked at once.
* Space: **O(1)** — duplicates are overwritten in place.
""",
            code=r"""
class RemoveDuplicates {
public:
    int removeDuplicates(std::vector<int>& nums) {
        int k = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] != nums[k - 1]) {
                nums[k++] = nums[i];
            }
        }
        return k;
    }
};
""",
            trace=r"""
function run(a) {
  let k = 1;
  A.step('Because the array is sorted, duplicates sit next to each other. The first value is always kept, so k starts at 1.', A.arr('nums', a, { ptr: [[1, 'i'], [1, 'k']], hl: { 0: 'ok' } }), A.vars({ k }));
  for (let i = 1; i < a.length; i++) {
    const keep = [...Array(k).keys()].map(x => [x, 'ok']);
    if (a[i] !== a[k - 1]) {
      a[k] = a[i];
      A.step(`${a[i]} differs from the last kept value ${a[k - 1]}. It is new: write it at index ${k}.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[k, 'ok'], [i, 'cur']]) }), A.vars({ k: k + 1 }));
      k++;
    } else {
      A.step(`${a[i]} equals the last kept value. It is a duplicate, so skip it.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[k - 1, 'sel'], [i, 'bad']]) }), A.vars({ k }));
    }
  }
  A.step(`Done. There are ${k} unique values at the front of the array.`, A.arr('nums', a, { hl: a.map((_, x) => [x, x < k ? 'ok' : 'dim']) }), A.text('Result', `k = ${k}`, 'ok'));
}
A.scenario('Runs of duplicates', 'nums = [0,0,1,1,1,2,2,3]', () => run([0, 0, 1, 1, 1, 2, 2, 3]));
A.scenario('Already unique', 'nums = [1,2,3]', () => run([1, 2, 3]));
A.scenario('Edge: all equal', 'nums = [2,2,2,2]', () => run([2, 2, 2, 2]));
""",
        ),
    ],
)
