"""39. Combination Sum"""

PROBLEM = dict(
    num=39,
    slug='combination-sum',
    title='Combination Sum',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given **distinct** positive `candidates` and a `target`, return all unique combinations whose sum is `target`. Each candidate may be
used **any number of times**. Two combinations are different if some number is used a different number of times.

**Example**
```
Input:  candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
```

**Constraints**
* `1 <= candidates.length <= 30`; `2 <= candidates[i] <= 40`; `1 <= target <= 40`
""",
    test=r"""
static CombinationSum solution;

TEST(example1) { expectEqual({{2, 2, 3}, {7}}, solution.combinationSum({2, 3, 6, 7}, 7)); }

TEST(example2) { expectEqual({{2, 2, 2, 2}, {2, 3, 3}, {3, 5}}, solution.combinationSum({2, 3, 5}, 8)); }

TEST(none) { expectEqual({}, solution.combinationSum({2}, 1)); }
""",
    versions=[
        dict(
            name='Build up by sums',
            idea='Collect all combinations for every sum from 0 to the target.',
            approach=r"""
**Table of combinations.** `ways[s]` holds all combinations with the sum `s`. Take the candidates one after the other; each combination for `s - candidate` plus the candidate is one for `s`. Since candidates are added in order, no combination appears twice. All smaller sums are stored as well, also those that never lead to the target.

* Time: **O(T · C)** — `T` is the target, `C` the number of stored combinations with their lengths; exponential in the worst case.
* Space: **O(T · C)** — all combinations of all sums.
""",
            code=r"""
class CombinationSum {
public:
    std::vector<std::vector<int>> combinationSum(const std::vector<int>& candidates, int target) {
        std::vector<int> sorted = candidates;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<std::vector<int>>> ways(target + 1);
        ways[0].emplace_back();
        for (int candidate : sorted) {
            for (int s = candidate; s <= target; ++s) {
                for (const std::vector<int>& smaller : ways[s - candidate]) {
                    std::vector<int> longer = smaller;
                    longer.push_back(candidate);
                    ways[s].push_back(std::move(longer));
                }
            }
        }
        return ways[target];
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(C, t) {
  const W = [...Array(t + 1)].map(() => []); W[0].push([]); const F = () => A.map('combinations by sum', Object.fromEntries(W.map((l, s) => [s, l.map(c => c.join('+') || 'empty').join(', ') || '–']))); A.step('Only the sum 0 is possible: with nothing.', A.arr('candidates', C), F()); for (const c of C.slice().sort((a, b) => a - b)) { for (let s = c; s <= t; s++) { if (!W[s - c].length) continue; for (const w of W[s - c].slice()) W[s].push([...w, c]); A.step(`Add ${c} to the combinations of ${s - c}: sum ${s}.`, A.arr('candidates', C, { hl: { [C.indexOf(c)]: 'cur' } }), F()); } } A.step(`${W[t].length} combination${W[t].length === 1 ? '' : 's'} for ${t}.`, A.arr('Result', W[t].map(c => c.join('+')), { noIdx: true }));
}
A.scenario('Target 7', '[2,3,6,7]', () => run([2, 3, 6, 7], 7));
A.scenario('Target 8', '[2,3,5]', () => run([2, 3, 5], 8));
""",
        ),
        dict(
            name='Sorted backtracking',
            idea='Try candidates in sorted order, allowing reuse; stop a branch as soon as a candidate exceeds what remains.',
            approach=r"""
**Backtracking from a start index.** Sort the candidates. `bt(start, remaining)`: if `remaining == 0`, record the path. Otherwise for
`i >= start`, break once `candidates[i] > remaining`; else push it and recurse with the **same** `i` (reuse allowed).

* Time: **O(N^(T/M))** — roughly, with T the target and M the smallest candidate (the depth of the search tree).
* Space: **O(T/M)** — the recursion depth.
""",
            code=r"""
class CombinationSum {
public:
    std::vector<std::vector<int>> combinationSum(const std::vector<int>& candidates, int target) {
        std::vector<int> c = candidates;
        std::sort(c.begin(), c.end());
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        backtrack(c, 0, target, path, out);
        return out;
    }

private:
    void backtrack(const std::vector<int>& c, int start, int remaining, std::vector<int>& path,
                   std::vector<std::vector<int>>& out) {
        if (remaining == 0) {
            out.push_back(path);
            return;
        }
        for (int i = start; i < std::ssize(c) && c[i] <= remaining; ++i) {
            path.push_back(c[i]);
            backtrack(c, i, remaining - c[i], path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(cands, target) {
  const c = cands.slice().sort((x, y) => x - y), out = [], path = [];
  A.step(`Sorted candidates: [${c}]. Each may be reused. Stop a branch once a candidate is larger than what remains.`, A.arr('candidates', c), A.vars({ target }));
  (function bt(start, rem) {
    if (rem === 0) { out.push('[' + path + ']'); A.step(`[${path}] adds up to ${target}. Record it.`, A.stack('path', path), A.arr('found', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (let i = start; i < c.length; i++) {
      if (c[i] > rem) { A.step(`${c[i]} is larger than the remaining ${rem}. Every candidate after it is too, so stop this branch.`, A.arr('candidates', c, { hl: { [i]: 'bad' } }), A.stack('path', path), A.vars({ remaining: rem })); break; }
      path.push(c[i]);
      A.step(`Take ${c[i]}: ${rem - c[i]} remains.`, A.arr('candidates', c, { hl: { [i]: 'cur' } }), A.stack('path', path), A.vars({ remaining: rem - c[i] }));
      bt(i, rem - c[i]);
      path.pop();
    }
  })(0, target);
  A.step(`Combinations: ${out.join(', ')}.`, A.arr('found', out));
}
A.scenario('Target 7', 'candidates = [2,3,6,7]', () => run([2, 3, 6, 7], 7));
""",
        ),
    ],
)
