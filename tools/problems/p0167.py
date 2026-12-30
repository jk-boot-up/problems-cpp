"""167. Two Sum II - Input Array Is Sorted"""

PROBLEM = dict(
    num=167,
    slug='two-sum-ii-input-array-is-sorted',
    title='Two Sum II - Input Array Is Sorted',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`numbers` is sorted in non-decreasing order (1-indexed). Find two different positions `index1 < index2` whose values add up to
`target`, and return `[index1, index2]` (1-based). Exactly one solution exists. Use only constant extra space.

**Example 1**
```
Input:  numbers = [2,7,11,15], target = 9
Output: [1,2]
```

**Example 2**
```
Input:  numbers = [-1,0], target = -1
Output: [1,2]
```

**Constraints**
* `2 <= numbers.length <= 3 * 10^4`
* `-1000 <= numbers[i], target <= 1000`
""",
    test=r"""
static TwoSumII solution;

TEST(example1) { expectEqual({1, 2}, solution.twoSum({2, 7, 11, 15}, 9)); }

TEST(example2) { expectEqual({1, 3}, solution.twoSum({2, 3, 4}, 6)); }

TEST(negatives) { expectEqual({1, 2}, solution.twoSum({-1, 0}, -1)); }
""",
    versions=[
        dict(
            name='Binary search for the partner',
            idea='For each value, binary-search the rest of the sorted array for target minus that value.',
            approach=r"""
**Binary search.** For every `i`, search `numbers[i+1..n-1]` for `target - numbers[i]`.

* Time: **O(n log n)** — n binary searches.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class TwoSumII {
public:
    std::vector<int> twoSum(const std::vector<int>& numbers, int target) {
        for (int i = 0; i < std::ssize(numbers); ++i) {
            int want = target - numbers[i], lo = i + 1, hi = std::ssize(numbers) - 1;
            while (lo <= hi) {
                int mid = std::midpoint(lo, hi);
                if (numbers[mid] == want) return {i + 1, mid + 1};
                if (numbers[mid] < want) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        throw std::invalid_argument("No solution");
    }
};
""",
            trace=r"""
function run(a, target) {
  for (let i = 0; i < a.length; i++) {
    const want = target - a[i];
    let lo = i + 1, hi = a.length - 1;
    A.step(`Fix ${a[i]}. Its partner must be ${want}. Binary-search indices ${lo} to ${hi}.`, A.arr('numbers', a, { range: [lo, hi], hl: { [i]: 'alt' } }), A.vars({ target, want }));
    while (lo <= hi) {
      const mid = (lo + hi) >> 1;
      if (a[mid] === want) { A.step(`numbers[${mid}] = ${want}. Found the pair: [${i + 1}, ${mid + 1}].`, A.arr('numbers', a, { hl: { [i]: 'ok', [mid]: 'ok' } }), A.text('Result', `[${i + 1}, ${mid + 1}]`, 'ok')); return; }
      A.step(`numbers[${mid}] = ${a[mid]} is ${a[mid] < want ? 'too small, so search right' : 'too big, so search left'}.`, A.arr('numbers', a, { range: [lo, hi], ptr: [[mid, 'mid']], hl: { [i]: 'alt', [mid]: 'cur' } }), A.vars({ target, want }));
      if (a[mid] < want) lo = mid + 1; else hi = mid - 1;
    }
  }
}
A.scenario('Pair in the middle', 'numbers = [1,3,4,6,8,11], target = 10', () => run([1, 3, 4, 6, 8, 11], 10));
""",
        ),
        dict(
            name='Two pointers',
            idea='Sorted input: if the sum is too small move the left pointer right, if too big move the right pointer left.',
            approach=r"""
**Two pointers.** Start `l = 0`, `r = n - 1`. If `numbers[l] + numbers[r]` is too small, only a larger left value can help,
so `l++`; if too big, `r--`. Each move rules out a value that can't be part of the answer.

* Time: **O(n)** — the pointers move toward each other at most n times.
* Space: **O(1)** — two indices.
""",
            code=r"""
class TwoSumII {
public:
    std::vector<int> twoSum(const std::vector<int>& numbers, int target) {
        int l = 0, r = std::ssize(numbers) - 1;
        while (l < r) {
            int sum = numbers[l] + numbers[r];
            if (sum == target) {
                return {l + 1, r + 1};
            } else if (sum < target) {
                ++l;
            } else {
                --r;
            }
        }
        throw std::invalid_argument("No solution");
    }
};
""",
            trace=r"""
function run(a, target) {
  let l = 0, r = a.length - 1;
  const gone = [];
  A.step(`Find two values that add up to ${target}. Start with the smallest and the largest.`, A.arr('numbers', a, { ptr: [[l, 'l'], [r, 'r']] }), A.vars({ target }));
  while (l < r) {
    const s = a[l] + a[r];
    if (s === target) { A.step(`${a[l]} + ${a[r]} = ${target}. Found it. The 1-based answer is [${l + 1}, ${r + 1}].`, A.arr('numbers', a, { ptr: [[l, 'l'], [r, 'r']], hl: gone.concat([[l, 'ok'], [r, 'ok']]) }), A.text('Result', `[${l + 1}, ${r + 1}]`, 'ok')); return; }
    if (s < target) { A.step(`${a[l]} + ${a[r]} = ${s} is too small. ${a[l]} can't work with any value, so move l right.`, A.arr('numbers', a, { ptr: [[l, 'l'], [r, 'r']], hl: gone.concat([[l, 'bad'], [r, 'cur']]) }), A.vars({ target, sum: s })); gone.push([l, 'dim']); l++; }
    else { A.step(`${a[l]} + ${a[r]} = ${s} is too big. ${a[r]} can't work with any value, so move r left.`, A.arr('numbers', a, { ptr: [[l, 'l'], [r, 'r']], hl: gone.concat([[l, 'cur'], [r, 'bad']]) }), A.vars({ target, sum: s })); gone.push([r, 'dim']); r--; }
  }
}
A.scenario('Pair in the middle', 'numbers = [1,3,4,6,8,11], target = 10', () => run([1, 3, 4, 6, 8, 11], 10));
A.scenario('Pair at the start', 'numbers = [2,7,11,15], target = 9', () => run([2, 7, 11, 15], 9));
""",
        ),
    ],
)
