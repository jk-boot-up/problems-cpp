"""46. Permutations"""

PROBLEM = dict(
    num=46,
    slug='permutations',
    title='Permutations',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given an array `nums` of **distinct** integers, return all possible permutations, in any order.

**Example**
```
Input:  nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,2,1],[3,1,2]]
```

**Constraints**
* `1 <= nums.length <= 6`; values are distinct.
""",
    test=r"""
static Permutations solution;

TEST(three) {
    expectEqual(std::set<std::vector<int>>{{1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1}, {3, 1, 2}, {3, 2, 1}},
                asSet(solution.permute({1, 2, 3})));
}

TEST(count) { expectEqual(720, std::ssize(solution.permute({1, 2, 3, 4, 5, 6}))); }

TEST(single) { expectEqual({{1}}, solution.permute({1})); }
""",
    versions=[
        dict(
            name='Path with used flags',
            idea='Build each permutation in a path, marking which values are already used.',
            approach=r"""
**Used array.** At each depth try every value whose `used` flag is false; mark it, recurse, unmark.

* Time: **O(n · n!)** — n! leaves, each copied in O(n).
* Space: **O(n)** — the path, flags and recursion.
""",
            code=r"""
class Permutations {
public:
    std::vector<std::vector<int>> permute(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<bool> used(nums.size());
        std::vector<int> path;
        backtrack(nums, used, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& nums, std::vector<bool>& used, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == std::ssize(nums)) {
            out.push_back(path);
            return;
        }
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (used[i]) continue;
            used[i] = true;
            path.push_back(nums[i]);
            backtrack(nums, used, path, out);
            path.pop_back();
            used[i] = false;
        }
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(nums) {
  const used = nums.map(() => false), path = [], out = [];
  (function bt() {
    if (path.length === nums.length) { out.push('[' + path + ']'); A.step(`Record [${path}].`, A.stack('path', path), A.arr('permutations', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    nums.forEach((v, i) => { if (used[i]) return; used[i] = true; path.push(v); A.step(`Use ${v}.`, A.arr('nums', nums, { hl: Object.fromEntries(used.map((u, t) => [t, u ? 'sel' : ''])) }), A.stack('path', path)); bt(); path.pop(); used[i] = false; });
  })();
}
A.scenario('Three numbers', 'nums = [1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='In-place swapping',
            idea='Fix positions left to right by swapping each remaining value into the current position.',
            approach=r"""
**Swap into place.** `permute(i)`: positions `0..i-1` are fixed. For each `j >= i`, swap `nums[i]` and `nums[j]`, recurse with `i + 1`,
then swap back. At `i == n`, record the array.

* Time: **O(n · n!)** — n! permutations, each copied in O(n).
* Space: **O(n)** — the recursion depth (no "used" array needed).
""",
            code=r"""
class Permutations {
public:
    std::vector<std::vector<int>> permute(const std::vector<int>& nums) {
        std::vector<std::vector<int>> out;
        std::vector<int> a = nums;
        permute(a, 0, out);
        return out;
    }

private:
    void permute(std::vector<int>& a, int i, std::vector<std::vector<int>>& out) {
        if (i == std::ssize(a)) {
            std::vector<int> p(a.begin(), a.end());
            out.push_back(p);
            return;
        }
        for (int j = i; j < std::ssize(a); ++j) {
            swap(a, i, j);
            permute(a, i + 1, out);
            swap(a, i, j);
        }
    }

    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice(), out = [];
  A.step('Fix positions left to right. For each position, swap every remaining value into it, recurse, then swap back.', A.arr('nums', a), A.arr('permutations', out));
  (function perm(i) {
    if (i === a.length) { out.push('[' + a + ']'); A.step(`Every position is fixed: record [${a}].`, A.arr('nums', a, { hl: a.map((_, t) => [t, 'ok']) }), A.arr('permutations', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (let j = i; j < a.length; j++) {
      [a[i], a[j]] = [a[j], a[i]];
      A.step(`Position ${i}: swap in ${a[i]}${i !== j ? ` (from index ${j})` : ''}.`, A.arr('nums', a, { hl: a.map((_, t) => [t, t < i ? 'sel' : t === i ? 'cur' : '']) }), A.arr('permutations', out));
      perm(i + 1);
      [a[i], a[j]] = [a[j], a[i]];
    }
  })(0);
  A.step(`${out.length} permutations (${a.length}!).`, A.arr('permutations', out));
}
A.scenario('Three numbers', 'nums = [1,2,3]', () => run([1, 2, 3]));
""",
        ),
    ],
)
