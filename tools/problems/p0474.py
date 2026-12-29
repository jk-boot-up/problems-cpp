"""474. Ones and Zeroes"""

PROBLEM = dict(
    num=474,
    slug='ones-and-zeroes',
    title='Ones and Zeroes',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the size of the largest subset of the binary strings `strs` that has at most `m` zeros and `n` ones in total.

**Example**
```
["10","0001","111001","1","0"], m = 5, n = 3 → 4
["10","0","1"], m = 1, n = 1                 → 2
```

**Constraints**
* up to `600` strings with up to `100` characters, `1 <= m, n <= 100`
""",
    test=r"""
static OnesAndZeroes solution;

TEST(examples) {
    expectEqual(4, solution.findMaxForm({"10", "0001", "111001", "1", "0"}, 5, 3));
    expectEqual(2, solution.findMaxForm({"10", "0", "1"}, 1, 1));
    expectEqual(0, solution.findMaxForm({"000"}, 1, 1));
}
""",
    versions=[
        dict(
            name='Memoized choice',
            idea='Take or skip each string and store the results.',
            approach=r"""
**Top down.** The state is the next string and the remaining zeros and ones. Only the states that can really occur are computed, but the memory grows with the number of strings.

* Time: **O(s · m · n)** — each state once.
* Space: **O(s · m · n)** — the stored states.
""",
            code=r"""
class OnesAndZeroes {
    std::vector<std::vector<int>> weight;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;

public:
    int findMaxForm(const std::vector<std::string>& strs, int m, int n) {
        weight = std::vector<std::vector<int>>(strs.size(), std::vector<int>(2));
        for (int i = 0; i < std::ssize(strs); ++i)
            for (char c : strs[i]) ++weight[i][c - '0'];
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            strs.size(), std::vector<std::vector<std::optional<int>>>(m + 1, std::vector<std::optional<int>>(n + 1)));
        return best(0, m, n);
    }

private:
    int best(int i, int zeros, int ones) {
        if (i == std::ssize(weight)) return 0;
        if (memo[i][zeros][ones].has_value()) return *memo[i][zeros][ones];
        int result = best(i + 1, zeros, ones);
        if (weight[i][0] <= zeros && weight[i][1] <= ones)
            result = std::max(result, 1 + best(i + 1, zeros - weight[i][0], ones - weight[i][1]));
        memo[i][zeros][ones] = result;
        return result;
    }
};
""",
            tc='n3',
            sc='n3',
            trace=r"""
function run(S, m, n) {
  const W = S.map(s => [[...s].filter(c => c === '0').length, [...s].filter(c => c === '1').length]), M = {}; A.step('Decide for every string: take it or skip it.', A.arr('strs', S, { noIdx: true }), A.vars({ zeros: m, ones: n })); const f = (i, z, o) => { if (i === S.length) return 0; const k = `${i}: ${z}, ${o}`; if (M[k] !== undefined) return M[k]; let r = f(i + 1, z, o), t = 'skip'; if (W[i][0] <= z && W[i][1] <= o) { const x = 1 + f(i + 1, z - W[i][0], o - W[i][1]); if (x > r) { r = x; t = 'take'; } } else t = 'too large, skip'; M[k] = r; A.step(`"${S[i]}" with ${z} zeros and ${o} ones left: ${t}, best ${r}.`, A.arr('strs', S, { noIdx: true, hl: { [i]: t === 'take' ? 'ok' : 'cur' } }), A.vars({ 'zeros left': z, 'ones left': o, 'stored states': Object.keys(M).length })); return r; }; const r = f(0, m, n); A.step(`Result ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Five strings', 'm = 5, n = 3', () => run(['10', '0001', '111001', '1', '0'], 5, 3));
""",
        ),
        dict(
            name='Knapsack with two limits',
            idea='Each string is an item with two weights; go through the table backwards so that it is used only once.',
            approach=r"""
**0/1 knapsack.** `best[i][j]` is the largest number of strings with at most `i` zeros and `j` ones. For a string with `z` zeros and `o` ones, compare with `best[i - z][j - o] + 1`. Going from large to small indices makes sure that the entries used do not contain this string yet.

* Time: **O(s · m · n)** — a pass over the table for each of the `s` strings.
* Space: **O(m · n)** — one table.
""",
            code=r"""
class OnesAndZeroes {
public:
    int findMaxForm(const std::vector<std::string>& strs, int m, int n) {
        std::vector<std::vector<int>> best(m + 1, std::vector<int>(n + 1));
        for (const std::string& s : strs) {
            int zeros = 0;
            for (char c : s)
                if (c == '0') ++zeros;
            int ones = std::ssize(s) - zeros;
            for (int i = m; i >= zeros; --i)
                for (int j = n; j >= ones; --j) best[i][j] = std::max(best[i][j], best[i - zeros][j - ones] + 1);
        }
        return best[m][n];
    }
};
""",
            trace=r"""
function run(S, m, n) {
  const b = [...Array(m + 1)].map(() => new Array(n + 1).fill(0)); A.step('Row: allowed zeros. Column: allowed ones.', A.arr('strs', S, { noIdx: true }), A.grid('best', b)); S.forEach((s, k) => { const z = [...s].filter(c => c === '0').length, o = s.length - z, h = {}; for (let i = m; i >= z; i--) for (let j = n; j >= o; j--) if (b[i - z][j - o] + 1 > b[i][j]) { b[i][j] = b[i - z][j - o] + 1; h[`${i},${j}`] = 'ok'; } A.step(`"${s}" has ${z} zero${z === 1 ? '' : 's'} and ${o} one${o === 1 ? '' : 's'}: ${Object.keys(h).length} entries improve.`, A.arr('strs', S, { noIdx: true, hl: { [k]: 'cur' } }), A.grid('best', b, { hl: h })); }); A.step(`With ${m} zeros and ${n} ones: ${b[m][n]} strings.`, A.grid('best', b, { hl: { [`${m},${n}`]: 'ok' } })); A.step(`Result ${b[m][n]}.`, A.text('Result', b[m][n], 'ok'));
}
A.scenario('Five strings', 'm = 5, n = 3', () => run(['10', '0001', '111001', '1', '0'], 5, 3));
A.scenario('Small limits', 'm = 1, n = 1', () => run(['10', '0', '1'], 1, 1));
""",
        ),
    ],
)
