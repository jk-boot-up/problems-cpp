"""40. Combination Sum II"""

PROBLEM = dict(
    num=40,
    slug='combination-sum-ii',
    title='Combination Sum II',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Find all unique combinations of `candidates` that sum to `target`. Each candidate may be used **once**; the input may contain duplicates,
but the output must not contain duplicate combinations.

**Example**
```
candidates = [10,1,2,7,6,1,5], target = 8 → [[1,1,6],[1,2,5],[1,7],[2,6]]
```

**Constraints**
* `1 <= candidates.length <= 100`; `1 <= target <= 30`
""",
    test=r"""
static CombinationSumII solution;

TEST(example1) {
    expectEqual({{1, 1, 6}, {1, 2, 5}, {1, 7}, {2, 6}}, solution.combinationSum2({10, 1, 2, 7, 6, 1, 5}, 8));
}

TEST(example2) { expectEqual({{1, 2, 2}, {5}}, solution.combinationSum2({2, 5, 2, 1, 2}, 5)); }
""",
    versions=[
        dict(
            name='All selections and a set',
            idea='Take or leave each number and remove duplicate results with a set.',
            approach=r"""
**Subsets with deduplication.** Sort first, so equal selections have the same order. Each number is taken or left; the branch ends when the sum is too large. Since equal numbers are different elements, the same combination can arise several times, and the set keeps only one.

* Time: **O(2ⁿ · n)** — all selections, copied at a hit.
* Space: **O(2ⁿ · n)** — all hits in the set in the worst case.
""",
            code=r"""
class CombinationSumII {
public:
    std::vector<std::vector<int>> combinationSum2(const std::vector<int>& candidates, int target) {
        std::vector<int> sorted = candidates;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<int>> out;
        std::vector<int> chosen;
        MyHashSet<std::vector<int>> seen;
        choose(sorted, 0, target, chosen, seen, out);
        return out;
    }

private:
    void choose(const std::vector<int>& a, int i, int left, std::vector<int>& chosen, MyHashSet<std::vector<int>>& seen,
                std::vector<std::vector<int>>& out) {
        if (left == 0) {
            std::vector<int> copy = chosen;
            if (seen.insert(copy)) out.push_back(copy);
            return;
        }
        if (i == std::ssize(a) || left < 0) return;
        chosen.push_back(a[i]);
        choose(a, i + 1, left - a[i], chosen, seen, out);
        chosen.pop_back();
        choose(a, i + 1, left, chosen, seen, out);
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(C, t) {
  const a = C.slice().sort((x, y) => x - y), S = [], P = []; let d = 0; A.step(`Sort and search the sum ${t}.`, A.arr('candidates', a)); const V = c => [A.arr('candidates', a, { hl: Object.fromEntries(P.map(i => [i, c])) }), A.arr('set', S, { noIdx: true })]; const f = (i, l) => { if (!l) { const k = P.map(x => a[x]).join('+'), n = !S.includes(k); if (n) S.push(k); else d++; A.step(n ? `${k}: a new combination.` : `${k}: already in the set.`, V(n ? 'ok' : 'alt')); return; } if (i === a.length || l < 0) { if (l < 0) A.step(`${P.map(x => a[x]).join('+')} is too large.`, V('bad')); return; } P.push(i); f(i + 1, l - a[i]); P.pop(); f(i + 1, l); }; f(0, t); A.step(`${S.length} combinations, ${d} duplicate${d === 1 ? '' : 's'} removed.`, A.arr('Result', S, { noIdx: true }));
}
A.scenario('Sum 5', '[2,5,2,1,2]', () => run([2, 5, 2, 1, 2], 5));
A.scenario('Sum 4', '[1,1,2,3]', () => run([1, 1, 2, 3], 4));
""",
        ),
        dict(
            name='Sorted backtracking with skips',
            idea='Sorted backtracking where each candidate is used once and equal candidates are skipped at the same depth.',
            approach=r"""
**Backtracking.** Sort. At each depth iterate `i >= start`, skip `nums[i] == nums[i-1]` when `i > start`, stop once `nums[i] > remaining`,
and recurse with `i + 1` (no reuse).

* Time: **O(2ⁿ · n)** — worst case explores every subset.
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class CombinationSumII {
public:
    std::vector<std::vector<int>> combinationSum2(const std::vector<int>& candidates, int target) {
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
            if (i > start && c[i] == c[i - 1]) continue;
            path.push_back(c[i]);
            backtrack(c, i + 1, remaining - c[i], path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(cands, target) {
  const c = cands.slice().sort((x, y) => x - y), out = [], path = [];
  A.step(`Sorted: [${c}]. Each number is used at most once; equal numbers are not tried twice at the same depth.`, A.arr('candidates', c));
  (function bt(start, rem) {
    if (rem === 0) { out.push('[' + path + ']'); A.step(`[${path}] adds up to ${target}.`, A.stack('path', path), A.arr('found', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (let i = start; i < c.length && c[i] <= rem; i++) {
      if (i > start && c[i] === c[i - 1]) continue;
      path.push(c[i]); A.step(`Take ${c[i]}; ${rem - c[i]} remains.`, A.arr('candidates', c, { hl: { [i]: 'cur' } }), A.stack('path', path));
      bt(i + 1, rem - c[i]); path.pop();
    }
  })(0, target);
}
A.scenario('Target 5', 'candidates = [2,5,2,1,2]', () => run([2, 5, 2, 1, 2], 5));
""",
        ),
    ],
)
