"""31. Next Permutation"""

PROBLEM = dict(
    num=31,
    slug='next-permutation',
    title='Next Permutation',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Rearrange `nums` **in place** into the next lexicographically greater permutation. If it is the largest permutation, rearrange it
into the smallest (ascending) one.

**Example**
```
[1,2,3] → [1,3,2],   [3,2,1] → [1,2,3],   [1,1,5] → [1,5,1]
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static NextPermutation solution;

static std::vector<int> next(std::vector<int> a) {
    solution.nextPermutation(a);
    return a;
}

TEST(examples) {
    expectEqual({1, 3, 2}, next({1, 2, 3}));
    expectEqual({1, 2, 3}, next({3, 2, 1}));
    expectEqual({1, 5, 1}, next({1, 1, 5}));
}

TEST(middle) { expectEqual({1, 3, 1, 2}, next({1, 2, 3, 1})); }
""",
    versions=[
        dict(
            name='Search the last possible improvement',
            idea='Go through the places from the right and look for a larger number behind each.',
            approach=r"""
**Direct search.** The next permutation changes as far to the right as possible. For each place from the right, search the smallest larger number behind it. If there is one, swap both and sort everything behind the place. If no place can be improved, the order was the last one: sort the whole array.

* Time: **O(n²)** — one search per place.
* Space: **O(1)** — in place.
""",
            code=r"""
class NextPermutation {
public:
    void nextPermutation(std::vector<int>& nums) {
        for (int i = std::ssize(nums) - 2; i >= 0; --i) {
            int best = -1;
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[j] > nums[i] && (best < 0 || nums[j] < nums[best])) best = j;
            if (best < 0) continue;
            std::swap(nums[i], nums[best]);
            std::sort(nums.begin() + i + 1, nums.end());
            return;
        }
        std::sort(nums.begin(), nums.end());
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice(); const n = a.length; A.step('Change a place as far to the right as possible.', A.arr('nums', a)); for (let i = n - 2; i >= 0; i--) { let b = -1; for (let j = i + 1; j < n; j++) if (a[j] > a[i] && (b < 0 || a[j] < a[b])) b = j; A.step(b < 0 ? `Nothing behind index ${i} is larger than ${a[i]}.` : `The smallest number behind index ${i} larger than ${a[i]} is ${a[b]}.`, A.arr('nums', a, { range: [i + 1, n - 1], hl: { [i]: b < 0 ? 'bad' : 'cur', [b]: 'ok' } })); if (b < 0) continue; [a[i], a[b]] = [a[b], a[i]]; A.step('Swap both.', A.arr('nums', a, { hl: { [i]: 'ok', [b]: 'cur' } })); a = [...a.slice(0, i + 1), ...a.slice(i + 1).sort((x, y) => x - y)]; A.step('Sort everything behind it.', A.arr('nums', a, { range: [i + 1, n - 1] })); A.step('Next permutation.', A.arr('Result', a)); return; } a.sort((x, y) => x - y); A.step('It was the last permutation: begin again with the first.', A.arr('Result', a));
}
A.scenario('Change in the middle', '[1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Last permutation', '[4,3,2,1]', () => run([4, 3, 2, 1]));
""",
        ),
        dict(
            name='Pivot, swap, reverse',
            idea='Find the rightmost ascent, swap its left value with the next larger value to its right, then reverse the tail.',
            approach=r"""
**Three steps.** (1) From the right, find the first `i` with `nums[i] < nums[i+1]` (the pivot); the tail after it is non-increasing.
(2) If found, swap `nums[i]` with the rightmost value in the tail that is larger than it. (3) Reverse the tail, making it ascending.

* Time: **O(n)** — at most three linear scans.
* Space: **O(1)** — in place.
""",
            code=r"""
class NextPermutation {
public:
    void nextPermutation(std::vector<int>& nums) {
        int i = std::ssize(nums) - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) --i;
        if (i >= 0) {
            int j = std::ssize(nums) - 1;
            while (nums[j] <= nums[i]) --j;
            swap(nums, i, j);
        }
        for (int l = i + 1, r = std::ssize(nums) - 1; l < r; ++l, --r) swap(nums, l, r);
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            trace=r"""
function run(a) {
  let i = a.length - 2;
  A.step('From the right, find the first value that is smaller than its right neighbour: the pivot.', A.arr('nums', a));
  while (i >= 0 && a[i] >= a[i + 1]) i--;
  if (i < 0) { a.reverse(); A.step('The whole array is non-increasing: this is the largest permutation. Reverse it to get the smallest.', A.arr('nums', a, { hl: a.map((_, t) => [t, 'ok']) })); return; }
  A.step(`The pivot is ${a[i]} at index ${i}. Everything to its right is non-increasing.`, A.arr('nums', a, { hl: { [i]: 'cur', ...Object.fromEntries(a.slice(i + 1).map((_, t) => [i + 1 + t, 'sel'])) } }));
  let j = a.length - 1; while (a[j] <= a[i]) j--;
  [a[i], a[j]] = [a[j], a[i]];
  A.step(`Swap the pivot with ${a[i]}, the smallest value to its right that is larger than it.`, A.arr('nums', a, { hl: { [i]: 'ok', [j]: 'alt' } }));
  const tail = a.splice(i + 1).reverse(); a.push(...tail);
  A.step('Reverse the tail so it is ascending, the smallest possible order.', A.arr('nums', a, { hl: Object.fromEntries(tail.map((_, t) => [i + 1 + t, 'ok'])) }), A.text('Result', JSON.stringify(a), 'ok'));
}
A.scenario('Middle case', 'nums = [1,2,3,1]', () => run([1, 2, 3, 1]));
A.scenario('Edge: largest', 'nums = [3,2,1]', () => run([3, 2, 1]));
""",
        ),
    ],
)
