"""1092. Shortest Common Supersequence"""

PROBLEM = dict(
    num=1092,
    slug='shortest-common-supersequence',
    title='Shortest Common Supersequence',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Return a shortest string that has both `str1` and `str2` as subsequences. Any one is accepted.

**Example**
```
"abac", "cab"          → "cabac"
"aaaaaaaa", "aaaaaaaa" → "aaaaaaaa"
```

**Constraints**
* up to `1000` letters each
""",
    test=r"""
static ShortestSupersequence solution;

static bool contains(const std::string& s, const std::string& part) {
    int i = 0;
    for (char c : s) {
        if (i < std::ssize(part) && part[i] == c) ++i;
    }
    return i == std::ssize(part);
}

static void check(int length, const std::string& a, const std::string& b) {
    std::string s = solution.shortestCommonSupersequence(a, b);
    expectEqual(length, std::ssize(s));
    expectTrue(contains(s, a) && contains(s, b));
}

TEST(examples) {
    check(5, "abac", "cab");
    check(8, "aaaaaaaa", "aaaaaaaa");
    check(6, "abc", "xyz");
    check(7, "banana", "ananas");
}
""",
    versions=[
        dict(
            name='Store the strings themselves',
            idea='Keep the shortest supersequence of every pair of prefixes.',
            approach=r"""
**DP on strings.** For equal last letters, append it to the result of both shorter prefixes. Otherwise, append one of the two last letters to the shorter candidate. No way back is needed, but every step copies a string.

* Time: **O(n · m · (n + m))** — copying strings.
* Space: **O(m · (n + m))** — two rows of strings.
""",
            code=r"""
class ShortestSupersequence {
public:
    std::string shortestCommonSupersequence(const std::string& str1, const std::string& str2) {
        int m = std::ssize(str2);
        std::vector<std::string> above(m + 1);
        for (int j = 0; j <= m; ++j) above[j] = str2.substr(0, j);
        for (int i = 1; i <= std::ssize(str1); ++i) {
            std::vector<std::string> row(m + 1);
            row[0] = str1.substr(0, i);
            for (int j = 1; j <= m; ++j) {
                char a = str1[i - 1], b = str2[j - 1];
                if (a == b) row[j] = above[j - 1] + a;
                else row[j] = std::ssize(above[j]) <= std::ssize(row[j - 1]) ? above[j] + a : row[j - 1] + b;
            }
            above = std::move(row);
        }
        return above[m];
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(p, q) {
  const n = p.length, m = q.length, D = [...Array(n + 1)].map((_, i) => [...Array(m + 1)].map((_, j) => (i ? (j ? '' : p.slice(0, i)) : q.slice(0, j)))); A.step('If one prefix is empty, the other one is the result.', A.chars('str1', p), A.chars('str2', q), A.grid('supersequences', D)); for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) { const a = p[i - 1], b = q[j - 1]; let f, t; if (a === b) { f = [i - 1, j - 1]; t = `Equal letter ${a}`; D[i][j] = D[i - 1][j - 1] + a; } else if (D[i - 1][j].length <= D[i][j - 1].length) { f = [i - 1, j]; t = `Append ${a}`; D[i][j] = D[i - 1][j] + a; } else { f = [i, j - 1]; t = `Append ${b}`; D[i][j] = D[i][j - 1] + b; } A.step(`${t}: ${D[i][j]}.`, A.grid('supersequences', D, { hl: { [f.join()]: 'ok', [`${i},${j}`]: 'cur' } })); } A.step(`${D[n][m].length} letters.`, A.text('Result', D[n][m], 'ok'));
}
A.scenario('Two common letters', '"abac" and "cab"', () => run('abac', 'cab'));
""",
        ),
        dict(
            name='Common letters once',
            idea='Fill the table of longest common subsequences and walk back through it.',
            approach=r"""
**LCS and reconstruction.** Letters of a longest common subsequence are written once, all others separately. Walk back from the lower right corner: on equal letters, write one and go diagonally; otherwise, go to the larger neighbour and write the letter that is left behind. At a border, the rest of the other string follows.

* Time: **O(n · m)** — the table; the way back takes `n + m` steps.
* Space: **O(n · m)** — the table.
""",
            code=r"""
class ShortestSupersequence {
public:
    std::string shortestCommonSupersequence(const std::string& str1, const std::string& str2) {
        int i = std::ssize(str1), j = std::ssize(str2);
        std::vector<std::vector<int>> lcs(i + 1, std::vector<int>(j + 1));
        for (int a = 1; a <= i; ++a) {
            for (int b = 1; b <= j; ++b) {
                lcs[a][b] = str1[a - 1] == str2[b - 1] ? lcs[a - 1][b - 1] + 1 : std::max(lcs[a - 1][b], lcs[a][b - 1]);
            }
        }
        std::string out;  // built from the end
        while (i > 0 && j > 0) {
            if (str1[i - 1] == str2[j - 1]) {
                out += str1[--i];
                --j;
            } else if (lcs[i - 1][j] >= lcs[i][j - 1]) {
                out += str1[--i];
            } else {
                out += str2[--j];
            }
        }
        std::reverse(out.begin(), out.end());
        return str1.substr(0, i) + str2.substr(0, j) + out;
    }
};
""",
            trace=r"""
function run(p, q) {
  const n = p.length, m = q.length, L = [...Array(n + 1)].map(() => new Array(m + 1).fill(0)); A.step('Rows: prefixes of the first string, columns: prefixes of the second.', A.chars('str1', p), A.chars('str2', q)); for (let a = 1; a <= n; a++) { for (let b = 1; b <= m; b++) L[a][b] = p[a - 1] === q[b - 1] ? L[a - 1][b - 1] + 1 : Math.max(L[a - 1][b], L[a][b - 1]); A.step(`Longest common subsequences up to the ${p[a - 1]} at index ${a - 1}.`, A.grid('lcs', L, { hl: Object.fromEntries(L[a].map((_, b) => [`${a},${b}`, 'cur'])) })); } let i = n, j = m, o = ''; const T = {}; while (i && j) { const k = `${i},${j}`; T[k] = 'sel'; let t; if (p[i - 1] === q[j - 1]) { o = p[i - 1] + o; T[k] = 'ok'; t = `Both have ${p[i - 1]}: write it once.`; i--; j--; } else if (L[i - 1][j] >= L[i][j - 1]) { o = p[--i] + o; t = `Write ${p[i]} of the first string and go up.`; } else { o = q[--j] + o; t = `Write ${q[j]} of the second string and go left.`; } A.step(t, A.grid('lcs', L, { hl: { ...T, [k]: T[k] === 'ok' ? 'ok' : 'cur' } }), A.chars('result so far', o, { hl: { 0: 'cur' } })); } const r = p.slice(0, i) + q.slice(0, j); o = r + o; A.step(r ? `The rest "${r}" stands in front.` : 'Both strings are used up.', A.chars('result so far', o)); A.step(`${o.length} letters.`, A.text('Result', o, 'ok'));
}
A.scenario('Two common letters', '"abac" and "cab"', () => run('abac', 'cab'));
A.scenario('Similar words', '"banana" and "ananas"', () => run('banana', 'ananas'));
""",
        ),
    ],
)
