"""27. Remove Element"""

PROBLEM = dict(
    num=27,
    slug='remove-element',
    title='Remove Element',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Given an integer array `nums` and an integer `val`, remove every occurrence of `val` **in place** and return `k`, the number
of elements that are not equal to `val`. The first `k` slots of `nums` must hold those elements (in any order); what remains after
index `k - 1` does not matter.

**Example 1**
```
Input:  nums = [3,2,2,3], val = 3
Output: 2, nums = [2,2,_,_]
```

**Example 2**
```
Input:  nums = [0,1,2,2,3,0,4,2], val = 2
Output: 5, nums = [0,1,3,0,4,_,_,_]
```

**Constraints**
* `0 <= nums.length <= 100`
* `0 <= nums[i] <= 50`, `0 <= val <= 100`
""",
    test=r"""
static RemoveElement solution;

static void assertPrefix(const std::vector<int>& expected, const std::vector<int>& nums, int k) {
    expectEqual(static_cast<int>(expected.size()), k);
    std::vector<int> head = std::vector<int>(nums.begin(), nums.begin() + k);
    std::sort(head.begin(), head.end());
    std::vector<int> exp = expected;
    std::sort(exp.begin(), exp.end());
    expectEqual(exp, head);
}

TEST(example1) {
    std::vector<int> nums = {3, 2, 2, 3};
    assertPrefix({2, 2}, nums, solution.removeElement(nums, 3));
}

TEST(example2) {
    std::vector<int> nums = {0, 1, 2, 2, 3, 0, 4, 2};
    assertPrefix({0, 1, 3, 0, 4}, nums, solution.removeElement(nums, 2));
}

TEST(emptyArray) { expectEqual(0, solution.removeElement(lvalue(std::vector<int>{}), 1)); }

TEST(allRemoved) {
    std::vector<int> nums = {7, 7, 7};
    expectEqual(0, solution.removeElement(nums, 7));
}
""",
    versions=[
        dict(
            name='Shift the rest',
            idea='Close the gap after each removal by moving everything to the left.',
            approach=r"""
**Direct simulation.** Behind each removed value, all following numbers move one place to the left. The index stays, since a new number has arrived there.

* Time: **O(n²)** — up to `n` moves per removal.
* Space: **O(1)**
""",
            code=r"""
class RemoveElement {
public:
    int removeElement(std::vector<int>& nums, int val) {
        int size = std::ssize(nums), i = 0;
        while (i < size) {
            if (nums[i] != val) {
                ++i;
                continue;
            }
            for (int j = i + 1; j < size; ++j) nums[j - 1] = nums[j];
            --size;
        }
        return size;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, v) {
  a = a.slice(); let n = a.length, i = 0; A.step(`Remove every ${v}.`, A.arr('nums', a)); while (i < n) { if (a[i] !== v) { A.step(`${a[i]} stays.`, A.arr('nums', a, { range: [0, n - 1], hl: { [i]: 'ok' } }), A.vars({ size: n })); i++; continue; } for (let j = i + 1; j < n; j++) a[j - 1] = a[j]; n--; A.step(i < n ? `Remove ${v} at ${i}: move ${n - i} number${n - i > 1 ? 's' : ''} to the left.` : `Remove ${v} at the end.`, A.arr('nums', a, { range: [0, n - 1], hl: Object.fromEntries([...Array(n - i).keys()].map(k => [i + k, 'cur'])) }), A.vars({ size: n })); } A.step(`${n} numbers are left.`, A.arr('nums', a, { range: [0, n - 1] }), A.text('Result', n, 'ok'));
}
A.scenario('Mixed values', '[0,1,2,2,3,0,4,2], val = 2', () => run([0, 1, 2, 2, 3, 0, 4, 2], 2));
A.scenario('Everything is removed', '[7,7,7], val = 7', () => run([7, 7, 7], 7));
""",
        ),
        dict(
            name='Read-write pointers',
            idea='A write pointer keeps every value that is not val; the reader skips the ones that are.',
            approach=r"""
**Read/write pointers.** Scan the array with a reader `i`. Whenever `nums[i] != val`, copy it to `nums[k]` and advance `k`.
At the end, `k` is the number of kept values and they sit at the front.

* Time: **O(n)** — one pass over the array.
* Space: **O(1)** — the array is rewritten in place.
""",
            code=r"""
class RemoveElement {
public:
    int removeElement(std::vector<int>& nums, int val) {
        int k = 0;
        for (int x : nums) {
            if (x != val) {
                nums[k++] = x;
            }
        }
        return k;
    }
};
""",
            trace=r"""
function run(a, val) {
  let k = 0;
  A.step(`Remove every ${val}. The reader i scans the array; the writer k marks where the next kept value goes.`, A.arr('nums', a, { ptr: [[0, 'i'], [0, 'k']] }), A.vars({ val, k }));
  for (let i = 0; i < a.length; i++) {
    const keep = [...Array(k).keys()].map(x => [x, 'ok']);
    if (a[i] !== val) {
      const v = a[i]; a[k] = v;
      A.step(`nums[${i}] = ${v} is not ${val}, so keep it: write it at index ${k} and move k forward.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[k, 'ok']], i !== k ? [[i, 'cur']] : []) }), A.vars({ val, k: k + 1 }));
      k++;
    } else {
      A.step(`nums[${i}] equals ${val}, so skip it. k stays at ${k}.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: keep.concat([[i, 'bad']]) }), A.vars({ val, k }));
    }
  }
  A.step(`Done. k = ${k}: the first ${k} slots hold every value we kept.`, A.arr('nums', a, { hl: a.map((_, x) => [x, x < k ? 'ok' : 'dim']) }), A.text('Result', `k = ${k}`, 'ok'));
}
A.scenario('Mixed values', 'nums = [0,1,2,2,3,0,4,2], val = 2', () => run([0, 1, 2, 2, 3, 0, 4, 2], 2));
A.scenario('Short example', 'nums = [3,2,2,3], val = 3', () => run([3, 2, 2, 3], 3));
A.scenario('Edge: every value removed', 'nums = [7,7,7], val = 7', () => run([7, 7, 7], 7));
""",
        ),
    ],
)
