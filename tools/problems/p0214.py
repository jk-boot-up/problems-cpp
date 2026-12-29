"""214. Shortest Palindrome"""

PROBLEM = dict(
    num=214,
    slug='shortest-palindrome',
    title='Shortest Palindrome',
    diff='Hard',
    topic='String Matching',
    spec=r"""
Add characters in front of `s` to make it a palindrome. Return the shortest possible result.

**Example**
```
"aacecaaa" → "aaacecaaa"
"abcd"     → "dcbabcd"
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`
""",
    test=r"""
static ShortestPalindrome solution;

TEST(examples) {
    expectEqual("aaacecaaa", solution.shortestPalindrome("aacecaaa"));
    expectEqual("dcbabcd", solution.shortestPalindrome("abcd"));
    expectEqual("", solution.shortestPalindrome(""));
    expectEqual("aba", solution.shortestPalindrome("aba"));
    expectEqual("aaa", solution.shortestPalindrome("aaa"));
}
""",
    versions=[
        dict(
            name='Test every prefix',
            idea='Check prefixes from the longest to the shortest until one is a palindrome.',
            approach=r"""
**Two pointers.** For each end, compare characters from both sides. The first palindrome found is the longest.

* Time: **O(n²)** — up to n prefixes with up to n comparisons.
* Space: **O(n)** — the result.
""",
            code=r"""
class ShortestPalindrome {
public:
    std::string shortestPalindrome(const std::string& s) {
        int end = std::ssize(s);
        while (end > 0 && !palindrome(s, end)) --end;
        std::string tail = s.substr(end);
        std::reverse(tail.begin(), tail.end());
        return tail + s;
    }

private:
    bool palindrome(const std::string& s, int end) {
        for (int i = 0, j = end - 1; i < j; ++i, --j) {
            if (s[i] != s[j]) return false;
        }
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  A.step('Test prefixes, the longest first.', A.chars('s', s)); for (let e = s.length; e > 0; e--) { let i = 0, j = e - 1; while (i < j && s[i] === s[j]) { i++; j--; } const ok = i >= j; A.step(ok ? `"${s.slice(0, e)}" is a palindrome.` : `"${s.slice(0, e)}": '${s[i]}' and '${s[j]}' differ.`, A.chars('s', s, { range: [0, e - 1], hl: ok ? Object.fromEntries([...Array(e).keys()].map(k => [k, 'ok'])) : { [i]: 'bad', [j]: 'bad' } })); if (ok) { const r = [...s.slice(e)].reverse().join(''); A.step(`Mirror the rest, "${s.slice(e)}", in front.`, A.text('Result', r + s, 'ok')); return; } }
}
A.scenario('Only one letter fits', '"abcd"', () => run('abcd'));
A.scenario('Palindrome at the start', '"aacecaaa"', () => run('aacecaaa'));
""",
        ),
        dict(
            name='KMP on s + reverse',
            idea='Find the longest palindrome at the start of s; only the rest has to be mirrored in front.',
            approach=r"""
**Prefix that equals a reversed suffix.** A prefix of `s` is a palindrome exactly if it is also the end of `reverse(s)`. The KMP failure table of `s + "#" + reverse(s)` gives at its last position the longest prefix of `s` with this property. Put the reversed remainder in front.

* Time: **O(n)** — one failure table of length 2n + 1.
* Space: **O(n)** — the table.
""",
            code=r"""
class ShortestPalindrome {
public:
    std::string shortestPalindrome(const std::string& s) {
        std::string reversed = std::string(s.rbegin(), s.rend());
        std::string t = s + "#" + reversed;
        std::vector<int> fail(t.size());
        for (int i = 1, k = 0; i < std::ssize(t); ++i) {
            while (k > 0 && t[i] != t[k]) k = fail[k - 1];
            if (t[i] == t[k]) ++k;
            fail[i] = k;
        }
        return reversed.substr(0, std::ssize(s) - fail[std::ssize(t) - 1]) + s;
    }
};
""",
            trace=r"""
function run(s) {
  const r = [...s].reverse().join(''), t = s + '#' + r, f = [0]; A.step('Join s, a separator, and s reversed. Compute the failure table.', A.chars('text', t)); for (let i = 1, k = 0; i < t.length; i++) { while (k && t[i] !== t[k]) k = f[k - 1]; if (t[i] === t[k]) k++; f[i] = k; A.step(`Position ${i}, '${t[i]}': ${k ? `the last ${k} character${k > 1 ? 's equal' : ' equals'} the start` : 'nothing matches the start'}.`, A.chars('text', t, { hl: { ...Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('fail', f)); } const k = f.at(-1); A.step(`The first ${k} character${k > 1 ? 's' : ''} "${s.slice(0, k)}" form the longest palindrome at the start.`, A.chars('s', s, { hl: Object.fromEntries([...s].map((_, j) => [j, j < k ? 'ok' : 'bad'])) })); A.step(`Put "${r.slice(0, s.length - k)}" in front.`, A.text('Result', r.slice(0, s.length - k) + s, 'ok'));
}
A.scenario('Palindrome at the start', '"aacecaaa"', () => run('aacecaaa'));
A.scenario('Only one letter fits', '"abcd"', () => run('abcd'));
""",
        ),
    ],
)
