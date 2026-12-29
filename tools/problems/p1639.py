"""1639. Number of Ways to Form a Target String Given a Dictionary"""

PROBLEM = dict(
    num=1639,
    slug='number-of-ways-to-form-a-target-string-given-a-dictionary',
    title='Number of Ways to Form a Target String Given a Dictionary',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
All `words` have the same length. Build `target` from left to right: each letter is taken from some word at column `k`, and afterwards only columns right of `k` may be used in any word. Return the number of ways modulo `10^9 + 7`.

**Example**
```
["acca","bbbb","caca"], "aba" → 6
["abba","baab"], "bab"        → 4
```

**Constraints**
* up to `1000` words of up to `1000` letters
""",
    test=r"""
static WaysToFormTarget solution;

TEST(examples) {
    expectEqual(6, solution.numWays({"acca", "bbbb", "caca"}, "aba"));
    expectEqual(4, solution.numWays({"abba", "baab"}, "bab"));
    expectEqual(1, solution.numWays({"abcd"}, "abcd"));
    expectEqual(0, solution.numWays({"ab"}, "abc"));
}
""",
    versions=[
        dict(
            name='Memoized recursion',
            idea='Decide for each column and target position whether to use the column.',
            approach=r"""
**Use or skip.** `ways(j, column)` is `ways(j, column + 1)` plus the count of the needed letter times `ways(j + 1, column + 1)`. Each pair is stored.

* Time: **O(W · L + L · T)** — counting, then every pair once.
* Space: **O(L · T)** — the memo.
""",
            code=r"""
class WaysToFormTarget {
    std::vector<std::vector<int>> count;
    std::vector<std::vector<long long>> memo;
    std::string target;

public:
    int numWays(const std::vector<std::string>& words, const std::string& target) {
        int length = std::ssize(words[0]);
        this->target = target;
        count = std::vector<std::vector<int>>(length, std::vector<int>(26));
        for (const std::string& w : words)
            for (int c = 0; c < length; ++c) ++count[c][w[c] - 'a'];
        memo.assign(target.size(), std::vector<long long>(length, -1));
        return static_cast<int>(ways(0, 0));
    }

private:
    long long ways(int j, int column) {
        if (j == std::ssize(target)) return 1;
        if (std::ssize(count) - column < std::ssize(target) - j) return 0;
        if (memo[j][column] >= 0) return memo[j][column];
        long long use = count[column][target[j] - 'a'], sum = ways(j, column + 1);
        if (use > 0) sum += use * ways(j + 1, column + 1);
        return memo[j][column] = sum % 1'000'000'007;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(W, t) {
  const L = W[0].length, M = [...t].map(() => new Array(L).fill('')); const V = hl => [A.grid('words', W.map(x => [...x]), {}), A.grid(`memo (row: letter of "${t}", column: next column)`, M, { hl })]; A.step('Use or skip each column.', V({})); const f = (j, c) => { if (j === t.length) return 1; if (L - c < t.length - j) return 0; if (M[j][c] !== '') return M[j][c]; const n = W.filter(w => w[c] === t[j]).length, a = f(j, c + 1), b = n ? f(j + 1, c + 1) : 0; M[j][c] = a + n * b; A.step(`Letter ${j} ('${t[j]}') from column ${c} on: skip ${a}, use ${n} × ${b}, total ${M[j][c]}.`, V({ [`${j},${c}`]: 'ok' })); return M[j][c]; }; const r = f(0, 0); A.step(`${r} ways.`, A.text('Result', r, 'ok'));
}
A.scenario('Three words', '"aba"', () => run(['acca', 'bbbb', 'caca'], 'aba'));
""",
        ),
        dict(
            name='Column counts and one row',
            idea='Only how often a letter occurs in each column matters; use or skip every column once.',
            approach=r"""
**Go through the columns.** `ways[j]` counts the ways to build the first `j` letters with the columns seen so far. A new column may be skipped, or provide letter `j` in as many ways as this letter occurs in it: `ways[j] += ways[j - 1] · count`. Go from high `j` to low, so each column is used at most once.

* Time: **O(W · L + L · T)** — counting letters in `W` words of length `L`, then the table for a target of length `T`.
* Space: **O(T)** — one row, and 26 counters per column.
""",
            code=r"""
class WaysToFormTarget {
public:
    int numWays(const std::vector<std::string>& words, const std::string& target) {
        int mod = 1'000'000'007, t = std::ssize(target);
        std::vector<long long> ways(t + 1);
        ways[0] = 1;
        for (int column = 0; column < std::ssize(words[0]); ++column) {
            std::vector<int> count(26);
            for (const std::string& w : words) ++count[w[column] - 'a'];
            for (int j = std::min(t, column + 1); j > 0; --j)
                ways[j] = (ways[j] + ways[j - 1] * count[target[j - 1] - 'a']) % mod;
        }
        return static_cast<int>(ways[t]);
    }
};
""",
            trace=r"""
function run(W, t) {
  const w = [1, ...[...t].map(() => 0)], lab = ['""', ...[...t].map((_, i) => `"${t.slice(0, i + 1)}"`)]; const V = (c, hl) => [A.grid('words', W.map(x => [...x]), { hl: c === undefined ? {} : Object.fromEntries(W.map((_, i) => [`${i},${c}`, 'cur'])) }), A.arr(`ways for ${lab.join(', ')}`, w, { hl })]; A.step(`Build "${t}". There is one way to build nothing.`, V(undefined, { 0: 'ok' })); for (let c = 0; c < W[0].length; c++) { const n = {}; W.forEach(x => (n[x[c]] = (n[x[c]] || 0) + 1)); const hl = {}, s = []; for (let j = Math.min(t.length, c + 1); j > 0; j--) { const a = w[j - 1] * (n[t[j - 1]] || 0); if (a) { w[j] += a; hl[j] = 'ok'; s.push(`+${a} for ${lab[j]}`); } } A.step(`Column ${c} has ${Object.entries(n).map(([k, v]) => `${v} × ${k}`).join(', ')}: ${s.join(', ') || 'no use'}.`, V(c, hl)); } A.step(`${w.at(-1)} ways.`, A.text('Result', w.at(-1), 'ok'));
}
A.scenario('Three words', '"aba"', () => run(['acca', 'bbbb', 'caca'], 'aba'));
A.scenario('Two words', '"bab"', () => run(['abba', 'baab'], 'bab'));
""",
        ),
    ],
)
