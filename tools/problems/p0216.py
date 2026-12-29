"""216. Combination Sum III"""

PROBLEM = dict(
    num=216,
    slug='combination-sum-iii',
    title='Combination Sum III',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Find all combinations of `k` **distinct** digits from `1` to `9` that add up to `n`. Return each combination once, in any order.

**Example**
```
k = 3, n = 7 → [[1,2,4]]
k = 3, n = 9 → [[1,2,6],[1,3,5],[2,3,4]]
k = 4, n = 1 → []
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 60`
""",
    test=r"""
static CombinationSumIII solution;

TEST(examples) {
    expectEqual({{1, 2, 4}}, solution.combinationSum3(3, 7));
    expectEqual({{1, 2, 6}, {1, 3, 5}, {2, 3, 4}}, solution.combinationSum3(3, 9));
    expectEqual({}, solution.combinationSum3(4, 1));
    expectEqual({{1, 2, 3, 4, 5, 6, 7, 8, 9}}, solution.combinationSum3(9, 45));
}
""",
    versions=[
        dict(
            name='Test all bit patterns',
            idea='The digits 1 to 9 have only 512 subsets.',
            approach=r"""
**Brute force.** The highest of nine bits stands for 1. Counting down then delivers the combinations in the usual order. Keep a pattern if it has `k` ones and its digits have the sum `n`.

* Time: **O(2⁹ · 9)** — a fixed number of steps for nine digits.
* Space: **O(1)** — at most nine digits, besides the result.
""",
            code=r"""
class CombinationSumIII {
public:
    std::vector<std::vector<int>> combinationSum3(int k, int n) {
        std::vector<std::vector<int>> out;
        for (int mask = 511; mask > 0; --mask) {
            if (std::popcount(static_cast<unsigned>(mask)) != k) continue;
            std::vector<int> digits;
            int sum = 0;
            for (int digit = 1; digit <= 9; ++digit) {
                if (((mask >> (9 - digit)) & 1) == 0) continue;
                digits.push_back(digit);
                sum += digit;
            }
            if (sum == n) out.push_back(digits);
        }
        return out;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(k, n) {
  const O = []; let t = 0, s = 0; A.step(`Patterns with ${k} ones, digits with the sum ${n}.`, A.chars('digits', '123456789')); for (let m = 511; m > 0; m--) { const b = m.toString(2).padStart(9, '0'), D = [...b].map((c, i) => (c === '1' ? i + 1 : 0)).filter(Boolean); if (D.length !== k) { s++; continue; } t++; const v = D.reduce((x, y) => x + y, 0), o = v === n; if (o) O.push(D.join(' ')); if (o || t <= 4 || t % 9 === 0) A.step(`${D.join(' + ')} = ${v}${o ? ', a hit' : ''}.`, A.chars('pattern', b, { hl: Object.fromEntries(D.map(d => [d - 1, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true }), A.vars({ 'patterns with the right size': t })); } A.step(`${O.length} combination${O.length === 1 ? '' : 's'} among ${t} patterns with ${k} digits.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three hits', 'k = 3, n = 9', () => run(3, 9));
A.scenario('One hit', 'k = 2, n = 17', () => run(2, 17));
""",
        ),
        dict(
            name='Backtracking over digits 1–9',
            idea='Pick digits in increasing order and stop a branch as soon as the sum or the count overshoots.',
            approach=r"""
**Increasing choices.** Choosing digits in increasing order makes each combination appear once. From `start`, try each digit `d` no larger
than the remaining sum, recurse with `d + 1`, then undo. Record the path when it has `k` digits and the remainder is 0.

* Time: **O(C(9, k) · k)** — at most `C(9, k)` complete paths, each copied once.
* Space: **O(k)** — the recursion depth and path.
""",
            code=r"""
class CombinationSumIII {
public:
    std::vector<std::vector<int>> combinationSum3(int k, int n) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        dfs(1, k, n, path, out);
        return out;
    }

private:
    void dfs(int start, int k, int left, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == k) {
            if (left == 0) out.push_back(path);
            return;
        }
        for (int d = start; d <= 9 && d <= left; ++d) {
            path.push_back(d);
            dfs(d + 1, k, left - d, path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(k, n) {
  const out = [], path = [];
  A.step(`Pick ${k} distinct digits from 1–9 that sum to ${n}. Digits go in increasing order, so no combination is built twice.`, A.vars({ k, n }));
  (function dfs(start, left) {
    if (path.length === k) {
      if (left === 0) { out.push(path.slice()); A.step(`[${path}] has ${k} digits and sums to ${n}: record it.`, A.stack('path', path), A.arr('found', out.map(c => `[${c}]`), { hl: { [out.length - 1]: 'ok' } })); }
      else A.step(`[${path}] has ${k} digits but ${left} is still missing. Back up.`, A.stack('path', path), A.vars({ left }));
      return;
    }
    for (let d = start; d <= 9 && d <= left; d++) { path.push(d); dfs(d + 1, left - d); path.pop(); }
  })(1, n);
  A.step(`Search finished: ${out.length} combination${out.length === 1 ? '' : 's'}.`, A.arr('found', out.map(c => `[${c}]`)));
}
A.scenario('One answer', 'k = 3, n = 7', () => run(3, 7));
A.scenario('Three answers', 'k = 3, n = 9', () => run(3, 9));
""",
        ),
    ],
)
