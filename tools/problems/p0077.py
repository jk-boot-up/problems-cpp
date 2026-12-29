"""77. Combinations"""

PROBLEM = dict(
    num=77,
    slug='combinations',
    title='Combinations',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return all combinations of `k` numbers chosen from `1..n`, in any order.

**Example**
```
Input:  n = 4, k = 2
Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
```

**Constraints**
* `1 <= n <= 20`; `1 <= k <= n`
""",
    test=r"""
static Combinations solution;

TEST(fourChooseTwo) { expectEqual({{1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}}, solution.combine(4, 2)); }

TEST(chooseAll) { expectEqual({{1, 2, 3}}, solution.combine(3, 3)); }

TEST(count) { expectEqual(184756, std::ssize(solution.combine(20, 10))); }
""",
    versions=[
        dict(
            name='Filter all bit patterns',
            idea='Go through all subsets and keep those with k numbers.',
            approach=r"""
**Subsets as numbers.** Each bit stands for one number, the highest bit for 1. Counting down produces the usual order. Patterns with a different number of ones are skipped.

* Time: **O(2ⁿ · n)** — all patterns are tested.
* Space: **O(k)** — one combination, besides the result.
""",
            code=r"""
class Combinations {
public:
    std::vector<std::vector<int>> combine(int n, int k) {
        std::vector<std::vector<int>> out;
        for (int mask = (1 << n) - 1; mask >= 0; --mask) {
            if (std::popcount(static_cast<unsigned>(mask)) != k) continue;
            std::vector<int> chosen;
            for (int x = 1; x <= n; ++x)
                if (((mask >> (n - x)) & 1) == 1) chosen.push_back(x);
            out.push_back(std::move(chosen));
        }
        return out;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, k) {
  const O = []; A.step(`${2 ** n} patterns; keep those with ${k} ones.`, A.vars({ n, k })); for (let m = 2 ** n - 1; m >= 0; m--) { const b = m.toString(2).padStart(n, '0'), I = [...b].map((c, i) => (c === '1' ? i : -1)).filter(i => i >= 0), o = I.length === k; if (o) O.push(`[${I.map(i => i + 1)}]`); A.step(o ? `${b}: the numbers ${I.map(i => i + 1).join(', ')}.` : `${b}: ${I.length} one${I.length === 1 ? '' : 's'}, skip.`, A.chars('pattern', b, { hl: Object.fromEntries(I.map(i => [i, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} combinations.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two of four', 'n = 4, k = 2', () => run(4, 2));
A.scenario('Two of three', 'n = 3, k = 2', () => run(3, 2));
""",
        ),
        dict(
            name='Backtracking with pruning',
            idea='Choose numbers in increasing order so each set is built exactly once; stop early when too few numbers remain.',
            approach=r"""
**Increasing choices.** `backtrack(start)`: if the path has `k` numbers, record it. Otherwise try each `i` from `start` up to
`n - (k - path.size()) + 1` (later starts could not fill the remaining slots), push `i`, recurse with `i + 1`, pop.

* Time: **O(C(n, k) · k)** — one copy of length k per combination.
* Space: **O(k)** — the recursion depth and path.
""",
            code=r"""
class Combinations {
public:
    std::vector<std::vector<int>> combine(int n, int k) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(n, k, 1, path, out);
        return out;
    }

private:
    void backtrack(int n, int k, int start, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (std::ssize(path) == k) {
            out.push_back(path);
            return;
        }
        for (int i = start; i <= n - (k - std::ssize(path)) + 1; ++i) {
            path.push_back(i);
            backtrack(n, k, i + 1, path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(n, k) {
  const out = [], path = [];
  A.step(`Choose ${k} of 1..${n}, always in increasing order, so each set appears once.`, A.arr('numbers', [...Array(n)].map((_, i) => i + 1)), A.arr('combinations', out));
  (function bt(start) {
    if (path.length === k) { out.push('[' + path + ']'); A.step(`Path [${path}] has ${k} numbers. Record it.`, A.stack('path', path), A.arr('combinations', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    const last = n - (k - path.length) + 1;
    for (let i = start; i <= last; i++) {
      path.push(i);
      A.step(`Add ${i}. ${last < n ? `(Starting above ${last} could not fill the remaining slots, so those branches are pruned.)` : ''}`, A.arr('numbers', [...Array(n)].map((_, t) => t + 1), { hl: Object.fromEntries(path.map(v => [v - 1, 'sel']).concat([[i - 1, 'cur']])) }), A.stack('path', path), A.arr('combinations', out));
      bt(i + 1);
      path.pop();
    }
  })(1);
  A.step(`${out.length} combinations.`, A.arr('combinations', out));
}
A.scenario('4 choose 2', 'n = 4, k = 2', () => run(4, 2));
""",
        ),
    ],
)
