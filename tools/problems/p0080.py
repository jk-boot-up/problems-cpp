"""80. Remove Duplicates from Sorted Array II"""

PROBLEM = dict(
    num=80,
    slug='remove-duplicates-from-sorted-array-ii',
    title='Remove Duplicates from Sorted Array II',
    diff='Medium',
    topic='Array / String',
    spec=r"""
`nums` is sorted in non-decreasing order. Remove extra duplicates **in place** so that every distinct value appears **at most twice**,
keeping the relative order. Return `k`, the length of the result; the first `k` slots of `nums` must hold it. Use O(1) extra memory.

**Example 1**
```
Input:  nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
```

**Example 2**
```
Input:  nums = [0,0,1,1,1,1,2,3,3]
Output: 7, nums = [0,0,1,1,2,3,3,_,_]
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
* `-10^4 <= nums[i] <= 10^4`, sorted non-decreasing
""",
    test=r"""
static RemoveDuplicatesII solution;

TEST(example1) {
    std::vector<int> nums = {1, 1, 1, 2, 2, 3};
    int k = solution.removeDuplicates(nums);
    expectEqual({1, 1, 2, 2, 3}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(example2) {
    std::vector<int> nums = {0, 0, 1, 1, 1, 1, 2, 3, 3};
    int k = solution.removeDuplicates(nums);
    expectEqual({0, 0, 1, 1, 2, 3, 3}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(shortArrays) {
    expectEqual(1, solution.removeDuplicates(lvalue(std::vector<int>{1})));
    expectEqual(2, solution.removeDuplicates(lvalue(std::vector<int>{1, 1})));
}
""",
    versions=[
        dict(
            name='Count the values',
            idea='Count how often each number was already kept in a map.',
            approach=r"""
**Counter per value.** Keep a number only if it was kept fewer than two times. This also works for unsorted arrays, but it needs extra memory that the sorted order makes unnecessary.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the counters.
""",
            code=r"""
class RemoveDuplicatesII {
public:
    int removeDuplicates(std::vector<int>& nums) {
        MyHashMap<int, int> kept;
        int size = 0;
        for (int x : nums) {
            if (kept.getOrDefault(x, 0) == 2) continue;
            ++kept[x];
            nums[size++] = x;
        }
        return size;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); const C = new Map(); let k = 0; A.step('Keep each value at most twice.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const x = a[i], c = C.get(x) || 0, o = c < 2; if (o) { C.set(x, c + 1); a[k++] = x; } A.step(o ? `${x} at ${i}: copy ${c + 1}, write it to ${k - 1}.` : `${x} at ${i}: already kept twice, skip it.`, A.arr('nums', a, { hl: { [i]: o ? 'cur' : 'bad', ...(o ? { [k - 1]: 'ok' } : {}) } }), A.hashTable('kept', C, { hl: x }), A.vars({ size: k })); } A.step(`${k} numbers stay.`, A.arr('nums', a, { range: [0, k - 1] }), A.text('Result', k, 'ok'));
}
A.scenario('Triples', '[1,1,1,2,2,2,3]', () => run([1, 1, 1, 2, 2, 2, 3]));
A.scenario('Nothing to remove', '[1,1,2]', () => run([1, 1, 2]));
""",
        ),
        dict(
            name='Compare two back',
            idea='Keep a value only if it differs from the value two slots back in the kept prefix.',
            approach=r"""
**Compare with two back.** Keep a write index `k`. A value `x` may be written if `k < 2` or `x != nums[k - 2]`. If it equals
`nums[k-2]`, then because the array is sorted, `nums[k-2]` and `nums[k-1]` are both `x` already, so writing it would make a third copy.

* Time: **O(n)** — a single pass.
* Space: **O(1)** — in-place overwrite with one write index.
""",
            code=r"""
class RemoveDuplicatesII {
public:
    int removeDuplicates(std::vector<int>& nums) {
        int k = 0;
        for (int x : nums) {
            if (k < 2 || x != nums[k - 2]) {
                nums[k++] = x;
            }
        }
        return k;
    }
};
""",
            trace=r"""
function run(a) {
  let k = 0;
  A.step('Each value may appear at most twice. Write a value only if it differs from the value two slots behind the write index k.', A.arr('nums', a, { ptr: [[0, 'i'], [0, 'k']] }), A.vars({ k }));
  for (let i = 0; i < a.length; i++) {
    const x = a[i], keep = [...Array(k).keys()].map(t => [t, 'ok']);
    if (k < 2 || x !== a[k - 2]) {
      a[k] = x;
      A.step(k < 2 ? `The first two values are always kept. Write ${x} at index ${k}.` : `${x} differs from nums[${k - 2}] = ${a[k - 2]}, so it is at most the second copy. Keep it at index ${k}.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[k, 'ok']], k >= 2 ? [[k - 2, 'sel']] : []) }), A.vars({ k: k + 1 }));
      k++;
    } else {
      A.step(`${x} equals nums[${k - 2}], so two copies are already kept. Skip this third copy.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[k - 2, 'sel'], [i, 'bad']]) }), A.vars({ k }));
    }
  }
  A.step(`Done. k = ${k}.`, A.arr('nums', a, { hl: a.map((_, t) => [t, t < k ? 'ok' : 'dim']) }), A.text('Result', `k = ${k}`, 'ok'));
}
A.scenario('Triples to trim', 'nums = [1,1,1,2,2,2,3]', () => run([1, 1, 1, 2, 2, 2, 3]));
A.scenario('Long run', 'nums = [0,0,1,1,1,1,2]', () => run([0, 0, 1, 1, 1, 1, 2]));
A.scenario('Edge: nothing to trim', 'nums = [1,1,2]', () => run([1, 1, 2]));
""",
        ),
    ],
)
