"""72. Edit Distance"""

PROBLEM = dict(
    num=72,
    slug='edit-distance',
    title='Edit Distance',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the minimum number of operations (insert a character, delete a character, replace a character) to convert `word1` into `word2`.

**Example**
```
horse → ros:  3  (replace h→r, delete r, delete e)
intention → execution:  5
```

**Constraints**
* `0 <= word1.length, word2.length <= 500`; lowercase letters.
""",
    test=r"""
static EditDistance solution;

static void distances(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minDistance(a, b));
}

TEST(distancesTable) {
    distances("horse", "ros", 3);
    distances("intention", "execution", 5);
    distances("", "abc", 3);
    distances("abc", "abc", 0);
    distances("kitten", "sitting", 3);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Compare the last characters and try all three operations if they differ.',
            approach=r"""
**Direct translation.** If the last characters are equal, both words get shorter for free. Otherwise, take the cheapest of deleting, inserting and replacing, plus 1. The same pairs of prefixes are solved again and again.

* Time: **O(3^(m+n))** — three calls for each pair of different characters.
* Space: **O(m + n)** — recursion depth.
""",
            code=r"""
class EditDistance {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        return distance(word1, static_cast<int>(word1.size()), word2, static_cast<int>(word2.size()));
    }

private:
    int distance(const std::string& a, int i, const std::string& b, int j) {
        if (i == 0 || j == 0) return i + j;
        if (a[i - 1] == b[j - 1]) return distance(a, i - 1, b, j - 1);
        int delete_ = distance(a, i - 1, b, j), insert = distance(a, i, b, j - 1),
            replace = distance(a, i - 1, b, j - 1);
        return 1 + std::min(replace, std::min(delete_, insert));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, b) {
  let n = 0; const C = {}; A.step('Compare the ends of both words.', A.chars('word1', a), A.chars('word2', b)); const f = (i, j) => { n++; const k = `${a.slice(0, i) || '""'} → ${b.slice(0, j) || '""'}`; C[k] = (C[k] || 0) + 1; const V = () => [A.chars('word1', a, { range: i ? [0, i - 1] : [-1, -1], hl: { [i - 1]: 'cur' } }), A.chars('word2', b, { range: j ? [0, j - 1] : [-1, -1], hl: { [j - 1]: 'cur' } }), A.vars({ calls: n })]; if (!i || !j) { A.step(`${k}: ${i + j} operation${i + j === 1 ? '' : 's'}.`, V()); return i + j; } if (a[i - 1] === b[j - 1]) { A.step(`${k}: equal ends, nothing to do.`, V()); return f(i - 1, j - 1); } A.step(`${k}: different ends, try all three operations.${C[k] > 1 ? ' This was already solved before.' : ''}`, V()); const r = 1 + Math.min(f(i - 1, j), f(i, j - 1), f(i - 1, j - 1)); A.step(`${k}: ${r}.`, V()); return r; }; const r = f(a.length, b.length); A.step(`${r} operation${r === 1 ? "" : "s"}.`, A.text('Result', r, 'ok'));
}
A.scenario('Short words', 'cat → ut', () => run('cat', 'ut'));
A.scenario('One word is longer', 'ab → acb', () => run('ab', 'acb'));
""",
        ),
        dict(
            name='2D DP table',
            idea='d[i][j] = edits to turn the first i letters of word1 into the first j letters of word2; each cell takes the cheapest last edit.',
            approach=r"""
**Levenshtein DP.** `d[i][0] = i`, `d[0][j] = j`. If `word1[i-1] == word2[j-1]`, `d[i][j] = d[i-1][j-1]`; otherwise
`1 + min(d[i-1][j-1] (replace), d[i-1][j] (delete), d[i][j-1] (insert))`.

* Time: **O(m·n)** — every cell once.
* Space: **O(m·n)** — the table (one row would also do).
""",
            code=r"""
class EditDistance {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        int m = std::ssize(word1), n = std::ssize(word2);
        std::vector<std::vector<int>> d(m + 1, std::vector<int>(n + 1));
        for (int i = 0; i <= m; ++i) d[i][0] = i;
        for (int j = 0; j <= n; ++j) d[0][j] = j;
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (word1[i - 1] == word2[j - 1]) d[i][j] = d[i - 1][j - 1];
                else d[i][j] = 1 + std::min(d[i - 1][j - 1], std::min(d[i - 1][j], d[i][j - 1]));
            }
        }
        return d[m][n];
    }
};
""",
            trace=r"""
const dpGrid = (label, dp, hl, rowHead, colHead) => {
  const g = [[''].concat(colHead)].concat(dp.map((r, i) => [rowHead[i]].concat(r.map(v => (v === Infinity ? '∞' : v === null || v === undefined ? '' : v === true ? 'T' : v === false ? 'F' : v)))));
  const o = []; Object.entries(hl || {}).forEach(([k, c]) => { const [i, j] = k.split(',').map(Number); o.push([`${i + 1},${j + 1}`, c]); });
  for (let j = 0; j <= colHead.length; j++) o.push([`0,${j}`, 'dim']); for (let i = 1; i <= rowHead.length; i++) o.push([`${i},0`, 'dim']);
  return A.grid(label, g, { hl: o });
};

function run(a, b) {
  const m = a.length, n = b.length, d = [...Array(m + 1)].map((_, i) => [...Array(n + 1)].map((_, j) => (!i ? j : !j ? i : null)));
  A.step(`d[i][j] is the cost of turning the first i letters of "${a}" into the first j letters of "${b}". The first row and column are pure inserts or deletes.`, dpGrid('d', d, {}, ['∅', ...a], ['∅', ...b]));
  for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
    if (a[i - 1] === b[j - 1]) { d[i][j] = d[i - 1][j - 1]; A.step(`'${a[i - 1]}' = '${b[j - 1]}': no edit needed, so copy the diagonal (${d[i][j]}).`, dpGrid('d', d, { [`${i},${j}`]: 'ok', [`${i - 1},${j - 1}`]: 'sel' }, ['∅', ...a], ['∅', ...b])); continue; }
    const rep = d[i - 1][j - 1], del = d[i - 1][j], ins = d[i][j - 1], best = Math.min(rep, del, ins);
    d[i][j] = 1 + best;
    const which = best === rep ? 'replace' : best === del ? 'delete' : 'insert', from = best === rep ? `${i - 1},${j - 1}` : best === del ? `${i - 1},${j}` : `${i},${j - 1}`;
    A.step(`'${a[i - 1]}' ≠ '${b[j - 1]}': 1 + min(replace ${rep}, delete ${del}, insert ${ins}) = ${d[i][j]}, via ${which}.`, dpGrid('d', d, { [`${i},${j}`]: 'cur', [from]: 'sel' }, ['∅', ...a], ['∅', ...b]));
  }
  A.step(`The edit distance is ${d[m][n]}.`, A.text('Result', d[m][n], 'ok'));
}
A.scenario('horse → ros', 'word1 = "horse", word2 = "ros"', () => run('horse', 'ros'));
""",
        ),
    ],
)
