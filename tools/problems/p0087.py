"""87. Scramble String"""

PROBLEM = dict(
    num=87,
    slug='scramble-string',
    title='Scramble String',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
A string is scrambled by splitting it into two non-empty parts, optionally swapping them, and scrambling each part recursively. Return
`true` if `s2` is a scrambled string of `s1`.

**Example**
```
"great", "rgeat" → true,   "abcde", "caebd" → false,   "a", "a" → true
```

**Constraints**
* `1 <= s1.length <= 30`; `s2.length == s1.length`
""",
    test=r"""
static void checks(const std::string& a, const std::string& b, bool expected) {
    expectEqual(expected, ScrambleString().isScramble(a, b));
}

TEST(checksTable) {
    checks("great", "rgeat", true);
    checks("abcde", "caebd", false);
    checks("a", "a", true);
    checks("abcdbdacbdac", "bdacabcdbdac", true);
}
""",
    versions=[
        dict(
            name='Memoized recursion with pruning',
            idea="s2 is a scramble of s1 if some split of s1 matches s2's halves either in order or swapped, recursively.",
            approach=r"""
**Recursion + memo.** `scr(a, b)`: equal strings are true; different letter counts are false. Otherwise try every split length `k`:
(`a[..k]` ~ `b[..k]` and `a[k..]` ~ `b[k..]`) or (`a[..k]` ~ `b[n-k..]` and `a[k..]` ~ `b[..n-k]`). Memoize on `(a, b)` in a `MyHashMap`.

* Time: **O(n⁴)** — O(n³) distinct substring pairs, each trying O(n) splits.
* Space: **O(n³)** — the memo.
""",
            code=r"""
class ScrambleString {
    MyHashMap<std::string, bool> memo;

public:
    bool isScramble(const std::string& s1, const std::string& s2) {
        if (s1 == s2) return true;
        std::string key = s1 + "#" + s2;
        std::optional<bool> cached = memo.get(key);
        if (cached.has_value()) return *cached;
        int n = std::ssize(s1);
        std::vector<int> count(26);
        for (int i = 0; i < n; ++i) {
            ++count[s1[i] - 'a'];
            --count[s2[i] - 'a'];
        }
        bool result = false;
        for (int c : count) {
            if (c != 0) {
                memo[key] = false;
                return false;
            }
        }
        for (int k = 1; k < n && !result; ++k) {
            result = (isScramble(s1.substr(0, k), s2.substr(0, k)) && isScramble(s1.substr(k), s2.substr(k))) ||
                     (isScramble(s1.substr(0, k), s2.substr(n - k)) && isScramble(s1.substr(k), s2.substr(0, n - k)));
        }
        memo[key] = result;
        return result;
    }
};
""",
            trace=r"""
function run(s1, s2) {
  const memo = new Map(); const calls = [];
  const same = (a, b) => [...a].sort().join('') === [...b].sort().join('');
  const scr = (a, b) => {
    if (a === b) return true;
    const key = a + '#' + b; if (memo.has(key)) return memo.get(key);
    if (!same(a, b)) { memo.set(key, false); return false; }
    const n = a.length; let r = false;
    for (let k = 1; k < n && !r; k++) {
      const keep = scr(a.slice(0, k), b.slice(0, k)) && scr(a.slice(k), b.slice(k));
      const swap = !keep && scr(a.slice(0, k), b.slice(n - k)) && scr(a.slice(k), b.slice(0, n - k));
      r = keep || swap;
      if (n === s1.length || r) calls.push(`"${a}" | split ${k}: ${keep ? 'halves match in order' : swap ? 'halves match swapped' : 'no match'}`);
      if (r && n === s1.length) A.step(`Split "${a}" after ${k} letters: "${a.slice(0, k)}" + "${a.slice(k)}". ${keep ? 'Both halves are scrambles of the matching halves of s2.' : 'Swapped, the halves match s2.'}`, A.chars('s1', s1, { range: [0, k - 1] }), A.chars('s2', s2, keep ? { range: [0, k - 1] } : { range: [n - k, n - 1] }), A.arr('decisions', calls.slice(-6)));
    }
    memo.set(key, r); return r;
  };
  A.step('Try every split of s1. Each half must be a scramble of the matching part of s2, either in order or swapped. Letter counts prune early.', A.chars('s1', s1), A.chars('s2', s2));
  const res = scr(s1, s2);
  A.step(res ? 's2 is a scramble of s1.' : 'No split works.', A.vars({ memoEntries: memo.size }), A.text('Result', String(res), res ? 'ok' : 'bad'));
}
A.scenario('great → rgeat', 's1 = "great", s2 = "rgeat"', () => run('great', 'rgeat'));
""",
        ),
        dict(
            name='Table by length',
            idea='Decide all pairs of parts from short to long.',
            approach=r"""
**Bottom-up DP.** `ok[length][i][j]` tells whether the part of `s1` from `i` and the part of `s2` from `j` can be scrambled into each other. For each cut, compare front with front and back with back, or crosswise after a swap. All shorter lengths are already finished.

* Time: **O(n⁴)** — `n³` entries with up to `n` cuts; the chart has no class above n³.
* Space: **O(n³)** — the table.
""",
            code=r"""
class ScrambleString {
public:
    bool isScramble(const std::string& s1, const std::string& s2) {
        int n = std::ssize(s1);
        std::vector<std::vector<std::vector<bool>>> ok(n + 1, std::vector<std::vector<bool>>(n, std::vector<bool>(n)));
        for (int length = 1; length <= n; ++length) {
            for (int i = 0; i + length <= n; ++i) {
                for (int j = 0; j + length <= n; ++j) {
                    bool fits = length == 1 && s1[i] == s2[j];
                    for (int k = 1; k < length && !fits; ++k)
                        fits = (ok[k][i][j] && ok[length - k][i + k][j + k]) ||
                               (ok[k][i][j + length - k] && ok[length - k][i + k][j]);
                    ok[length][i][j] = fits;
                }
            }
        }
        return ok[n][0][0];
    }
};
""",
            tc='n3',
            sc='n3',
            trace=r"""
function run(s, t) {
  const n = s.length, K = Array.from({ length: n + 1 }, () => Array.from({ length: n }, () => Array(n).fill(''))); A.step('Row i: part of s1 from i. Column j: part of s2 from j.', A.chars('s1', s), A.chars('s2', t)); for (let l = 1; l <= n; l++) { for (let i = 0; i + l <= n; i++) for (let j = 0; j + l <= n; j++) { let f = l === 1 && s[i] === t[j], w = ''; for (let k = 1; k < l && !f; k++) { if (K[k][i][j] && K[l - k][i + k][j + k]) { f = true; w = `cut after ${k}, not swapped`; } else if (K[k][i][j + l - k] && K[l - k][i + k][j]) { f = true; w = `cut after ${k}, swapped`; } } K[l][i][j] = f ? '✓' : ''; if (f && l > 1) A.step(`Length ${l}: ${s.slice(i, i + l)} and ${t.slice(j, j + l)} fit, ${w}.`, A.chars('s1', s, { range: [i, i + l - 1] }), A.chars('s2', t, { range: [j, j + l - 1] }), A.grid(`length ${l}`, K[l], { hl: { [`${i},${j}`]: 'ok' } })); } if (l === 1) A.step('Length 1: equal letters.', A.chars('s1', s), A.chars('s2', t), A.grid('length 1', K[1], { hl: Object.fromEntries(K[1].flatMap((q, i) => q.map((x, j) => [x, `${i},${j}`])).filter(p => p[0]).map(p => [p[1], 'ok'])) })); } const o = !!K[n][0][0]; A.step(o ? 'The whole texts fit.' : 'The whole texts do not fit.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '"great" and "rgeat"', () => run('great', 'rgeat'));
A.scenario('Impossible', '"abcde" and "caebd"', () => run('abcde', 'caebd'));
""",
        ),
    ],
)
