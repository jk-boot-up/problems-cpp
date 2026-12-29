"""47. Permutations II"""

PROBLEM = dict(
    num=47,
    slug='permutations-ii',
    title='Permutations II',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
`nums` may contain duplicates. Return all **unique** permutations, in any order.

**Example**
```
[1,1,2] → [[1,1,2],[1,2,1],[2,1,1]]
```

**Constraints**
* `1 <= nums.length <= 8`
""",
    test=r"""
static PermutationsII solution;

TEST(duplicates) { expectEqual({{1, 1, 2}, {1, 2, 1}, {2, 1, 1}}, solution.permuteUnique({1, 1, 2})); }

TEST(distinct) { expectEqual(6, std::ssize(solution.permuteUnique({1, 2, 3}))); }
""",
    versions=[
        dict(
            name='Sorted backtracking with used flags',
            idea='Sort, and only use a duplicate value when its earlier twin is already in the path, so equal values keep a fixed order.',
            approach=r"""
**Order equal values.** Sort. Skip `nums[i]` if it is used, or if `nums[i] == nums[i-1]` and `nums[i-1]` is **not** used: that forces
equal values to be placed left to right, so each distinct arrangement appears once.

* Time: **O(n · n!)** — at most n! permutations, each copied in O(n).
* Space: **O(n)** — flags and recursion.
""",
            code=r"""
class PermutationsII {
public:
    std::vector<std::vector<int>> permuteUnique(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        std::vector<bool> used(a.size());
        std::vector<int> path;
        backtrack(a, used, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& a, std::vector<bool>& used, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == std::ssize(a)) {
            out.push_back(path);
            return;
        }
        for (int i = 0; i < std::ssize(a); ++i) {
            if (used[i] || (i > 0 && a[i] == a[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path.push_back(a[i]);
            backtrack(a, used, path, out);
            path.pop_back();
            used[i] = false;
        }
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice().sort((x, y) => x - y), used = a.map(() => false), path = [], out = [];
  (function bt() {
    if (path.length === a.length) { out.push('[' + path + ']'); A.step(`Record [${path}].`, A.arr('permutations', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (let i = 0; i < a.length; i++) {
      if (used[i]) continue;
      if (i > 0 && a[i] === a[i - 1] && !used[i - 1]) { A.step(`Skip this ${a[i]}: its earlier twin is unused, so this branch would repeat one we already explored.`, A.arr('sorted', a, { hl: { [i]: 'bad', [i - 1]: 'sel' } }), A.stack('path', path)); continue; }
      used[i] = true; path.push(a[i]); bt(); path.pop(); used[i] = false;
    }
  })();
}
A.scenario('With duplicates', 'nums = [1,1,2]', () => run([1, 1, 2]));
""",
        ),
        dict(
            name='Next permutation',
            idea='Begin with the sorted order and step to the next larger one.',
            approach=r"""
**No recursion, no marks.** The next permutation raises the last possible place as little as possible and reverses the rest. Equal numbers are handled automatically, because only strictly larger orders follow.

* Time: **O(n · r)** — `r` different orders with a copy each; at most O(n · n!).
* Space: **O(1)** — one array, besides the result.
""",
            code=r"""
class PermutationsII {
public:
    std::vector<std::vector<int>> permuteUnique(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> out;
        do {
            std::vector<int> copy(a.begin(), a.end());
            out.push_back(copy);
        } while (next(a));
        return out;
    }

private:
    bool next(std::vector<int>& a) {
        int i = std::ssize(a) - 2;
        while (i >= 0 && a[i] >= a[i + 1]) --i;
        if (i < 0) return false;
        int j = std::ssize(a) - 1;
        while (a[j] <= a[i]) --j;
        swap(a, i, j);
        for (int l = i + 1, r = std::ssize(a) - 1; l < r; ++l, --r) swap(a, l, r);
        return true;
    }

    void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); const O = [[...a]], n = a.length; const F = () => A.arr('found', O.map(o => o.join('')), { noIdx: true }); A.step('Begin with the smallest order.', A.arr('nums', a), F()); for (;;) { let i = n - 2; while (i >= 0 && a[i] >= a[i + 1]) i--; if (i < 0) break; let j = n - 1; while (a[j] <= a[i]) j--; A.step(`${a[i]} at ${i} can be raised: swap it with ${a[j]} and reverse the rest.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'sel' } }), F()); [a[i], a[j]] = [a[j], a[i]]; a = [...a.slice(0, i + 1), ...a.slice(i + 1).reverse()]; O.push([...a]); A.step(`Next order: ${a.join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, k) => [k, 'ok'])) }), F()); } A.step('All numbers fall: this was the last order.', A.arr('Result', O.map(o => `[${o}]`), { noIdx: true }));
}
A.scenario('One repeated number', '[1,1,2]', () => run([1, 1, 2]));
A.scenario('Two repeated numbers', '[1,2,2,1]', () => run([1, 2, 2, 1]));
""",
        ),
    ],
)
