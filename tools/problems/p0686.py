"""686. Repeated String Match"""

PROBLEM = dict(
    num=686,
    slug='repeated-string-match',
    title='Repeated String Match',
    diff='Medium',
    topic='String Matching',
    spec=r"""
Return how often `a` must be repeated so that `b` is a substring of the result, or -1.

**Example**
```
a = "abcd", b = "cdabcdab" → 3
a = "a", b = "aa"          → 2
```

**Constraints**
* up to `10^4` letters each
""",
    test=r"""
static RepeatedStringMatch solution;

TEST(examples) {
    expectEqual(3, solution.repeatedStringMatch("abcd", "cdabcdab"));
    expectEqual(2, solution.repeatedStringMatch("a", "aa"));
    expectEqual(-1, solution.repeatedStringMatch("abc", "wxyz"));
    expectEqual(4, solution.repeatedStringMatch("abc", "cabcabca"));
    expectEqual(1, solution.repeatedStringMatch("abc", "b"));
    expectEqual(-1, solution.repeatedStringMatch("aaab", "bb"));
}
""",
    versions=[
        dict(
            name='Repeat and search',
            idea='Repeat a until it is long enough, search, and try once more with one additional copy.',
            approach=r"""
**Two attempts.** At least `⌈m / n⌉` copies are needed for the length. If `b` begins in the middle of `a`, one more may be needed, but never two.

* Time: **O((n + m) · m)** — `contains` in the worst case.
* Space: **O(n + m)** — the repeated string.
""",
            code=r"""
class RepeatedStringMatch {
public:
    int repeatedStringMatch(const std::string& a, const std::string& b) {
        int copies = (std::ssize(b) + std::ssize(a) - 1) / std::ssize(a);
        if (repeat(a, copies).find(b) != std::string::npos) return copies;
        return (repeat(a, copies + 1).find(b) != std::string::npos) ? copies + 1 : -1;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const c = Math.ceil(b.length / a.length); A.step('How long must the text be?', A.chars('a', a), A.chars('b', b)); A.step(`⌈${b.length} / ${a.length}⌉ = ${c} copies reach the length of b.`, A.vars({ copies: c })); for (const k of [c, c + 1]) { const t = a.repeat(k), i = t.indexOf(b); A.step(`${k} copies: b ${i < 0 ? 'does not occur' : `occurs at index ${i}`}.`, A.chars('text', t, { hl: i < 0 ? {} : Object.fromEntries([...b].map((_, j) => [i + j, 'ok'])) })); if (i >= 0) { A.step(`${k} copies are needed.`, A.text('Result', k, 'ok')); return; } } A.step('More copies would not help.', A.text('Result', -1, 'bad'));
}
A.scenario('One more copy', 'a = "abcd"', () => run('abcd', 'cdabcdab'));
A.scenario('Impossible', 'a = "abc"', () => run('abc', 'cac'));
""",
        ),
        dict(
            name='KMP on a circular text',
            idea='Read a in a circle and search b; the match must begin within the first copy.',
            approach=r"""
**No repeated string needed.** The character at position `i` is `a[i mod n]`. The border table of KMP avoids going back in the text. A match that begins at `n` or later would also begin earlier by `n`, so stop when the current start reaches `n`. If the match ends at index `i`, `i / n + 1` copies are used.

* Time: **O(n + m)** — table and search.
* Space: **O(m)** — the border table.
""",
            code=r"""
class RepeatedStringMatch {
public:
    int repeatedStringMatch(const std::string& a, const std::string& b) {
        int n = std::ssize(a), m = std::ssize(b);
        std::vector<int> border(m);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && b[i] != b[k]) k = border[k - 1];
            if (b[i] == b[k]) ++k;
            border[i] = k;
        }
        for (int i = 0, k = 0; i - k < n; ++i) {
            char c = a[i % n];
            while (k > 0 && c != b[k]) k = border[k - 1];
            if (c == b[k]) ++k;
            if (k == m) return i / n + 1;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(a, b) {
  const n = a.length, m = b.length, B = [0]; for (let i = 1, k = 0; i < m; i++) { while (k && b[i] !== b[k]) k = B[k - 1]; if (b[i] === b[k]) k++; B[i] = k; } A.step('Search b while reading a in a circle.', A.chars('a', a), A.chars('b', b)); A.step('Border table of b.', A.chars('b', b), A.arr('border', B)); let k = 0; for (let i = 0; i - k < n; i++) { const c = a[i % n], o = k; while (k && c !== b[k]) k = B[k - 1]; const f = k !== o; if (c === b[k]) k++; A.step(`Copy ${Math.floor(i / n) + 1}, ${c}: ${f ? 'fall back, ' : ''}${k} character${k === 1 ? '' : 's'} matched.`, A.chars('a', a, { hl: { [i % n]: k ? 'cur' : 'bad' } }), A.chars('b', b, { hl: Object.fromEntries([...Array(k).keys()].map(j => [j, 'ok'])) }), A.vars({ position: i, 'match begins at': i - k + 1 })); if (k === m) { A.step(`${Math.floor(i / n) + 1} copies are needed.`, A.text('Result', Math.floor(i / n) + 1, 'ok')); return; } } A.step('The start has left the first copy: impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Three copies', 'a = "abcd"', () => run('abcd', 'cdabcdab'));
A.scenario('With falling back', 'a = "aab"', () => run('aab', 'abaaba'));
A.scenario('Impossible', 'a = "abc"', () => run('abc', 'cac'));
""",
        ),
    ],
)
