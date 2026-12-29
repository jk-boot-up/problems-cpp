"""131. Palindrome Partitioning"""

PROBLEM = dict(
    num=131,
    slug='palindrome-partitioning',
    title='Palindrome Partitioning',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Partition `s` so that every piece is a palindrome. Return all such partitions.

**Example**
```
"aab" → [["a","a","b"],["aa","b"]]
```

**Constraints**
* `1 <= s.length <= 16`; lowercase letters.
""",
    test=r"""
static PalindromePartitioning solution;

TEST(aab) { expectEqual({{"a", "a", "b"}, {"aa", "b"}}, solution.partition("aab")); }

TEST(single) { expectEqual({{"a"}}, solution.partition("a")); }
""",
    versions=[
        dict(
            name='All cuts as bits',
            idea='Each gap is cut or not; test the parts of every combination.',
            approach=r"""
**Brute force.** `n` letters have `n - 1` gaps, so there are 2ⁿ⁻¹ ways to cut. The highest bit stands for the first gap, and a set bit means no cut, so counting down brings short first parts to the front.

* Time: **O(n · 2ⁿ)** — all ways, each tested in linear time.
* Space: **O(n)** — the parts of one way, besides the result.
""",
            code=r"""
class PalindromePartitioning {
public:
    std::vector<std::vector<std::string>> partition(const std::string& s) {
        int gaps = std::ssize(s) - 1;
        std::vector<std::vector<std::string>> out;
        for (int cuts = (1 << gaps) - 1; cuts >= 0; --cuts) {
            std::vector<std::string> parts;
            int start = 0;
            for (int i = 0; i <= gaps; ++i) {
                if (i < gaps && (cuts >> (gaps - 1 - i) & 1) == 0) continue;
                parts.push_back(s.substr(start, i + 1 - start));
                start = i + 1;
            }
            if (std::all_of(parts.begin(), parts.end(), isPalindrome)) out.push_back(parts);
        }
        return out;
    }

private:
    static bool isPalindrome(const std::string& p) { return std::equal(p.begin(), p.end(), p.rbegin()); }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  const g = s.length - 1, O = []; A.step(`${g} gaps, so ${2 ** g} ways to cut.`, A.chars('s', s)); for (let c = 2 ** g - 1; c >= 0; c--) { const P = []; let b = 0; for (let i = 0; i <= g; i++) if (i === g || (c >> (g - 1 - i)) & 1) { P.push(s.slice(b, i + 1)); b = i + 1; } const x = P.findIndex(p => p !== [...p].reverse().join('')), o = x < 0; if (o) O.push(P.join(' | ')); A.step(o ? `${P.join(' | ')}: all parts are palindromes.` : `${P.join(' | ')}: ${P[x]} is no palindrome.`, A.arr('parts', P, { hl: o ? Object.fromEntries(P.map((_, i) => [i, 'ok'])) : { [x]: 'bad' } }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} way${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two ways', '"aab"', () => run('aab'));
A.scenario('Four letters', '"abba"', () => run('abba'));
""",
        ),
        dict(
            name='Backtracking over prefixes',
            idea='Cut off a palindromic prefix, then partition the rest the same way.',
            approach=r"""
**Backtracking.** From `start`, try every end `e` where `s[start..e]` is a palindrome (two-pointer check), add it to the path and recurse
from `e + 1`. Reaching the end records the path.

* Time: **O(n · 2ⁿ)** — up to 2ⁿ⁻¹ ways to cut, each checked in O(n).
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class PalindromePartitioning {
public:
    std::vector<std::vector<std::string>> partition(const std::string& s) {
        std::vector<std::vector<std::string>> out;
        std::vector<std::string> path;
        backtrack(s, 0, path, out);
        return out;
    }

private:
    void backtrack(const std::string& s, int start, std::vector<std::string>& path,
                   std::vector<std::vector<std::string>>& out) {
        if (start == std::ssize(s)) {
            out.push_back(path);
            return;
        }
        for (int end = start; end < std::ssize(s); ++end) {
            if (isPalindrome(s, start, end)) {
                path.push_back(s.substr(start, end + 1 - start));
                backtrack(s, end + 1, path, out);
                path.pop_back();
            }
        }
    }

    static bool isPalindrome(const std::string& s, int l, int r) {
        while (l < r) {
            if (s[l++] != s[r--]) return false;
        }
        return true;
    }
};
""",
            trace=r"""
const pal = s => s === [...s].reverse().join('');
function run(s) {
  const out = [], path = [];
  (function bt(start) {
    if (start === s.length) { out.push('[' + path.join(',') + ']'); A.step(`Reached the end: record ${out[out.length - 1]}.`, A.arr('partitions', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (let e = start; e < s.length; e++) {
      const piece = s.slice(start, e + 1), ok = pal(piece);
      A.step(`"${piece}" ${ok ? 'is a palindrome: cut it off and continue' : 'is not a palindrome: skip'}.`, A.chars('s', s, { range: [start, e], hl: Object.fromEntries([...piece].map((_, t) => [start + t, ok ? 'ok' : 'bad'])) }), A.stack('pieces', path));
      if (ok) { path.push(piece); bt(e + 1); path.pop(); }
    }
  })(0);
}
A.scenario('aab', 's = "aab"', () => run('aab'));
""",
        ),
    ],
)
