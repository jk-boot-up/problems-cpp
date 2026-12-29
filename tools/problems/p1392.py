"""1392. Longest Happy Prefix"""

PROBLEM = dict(
    num=1392,
    slug='longest-happy-prefix',
    title='Longest Happy Prefix',
    diff='Hard',
    topic='String Matching',
    spec=r"""
A happy prefix is a non-empty prefix of `s` that is also a suffix, but not the whole string. Return the longest one, or `""`.

**Example**
```
"level"  → "l"
"ababab" → "abab"
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static HappyPrefix solution;

TEST(examples) {
    expectEqual("l", solution.longestPrefix("level"));
    expectEqual("abab", solution.longestPrefix("ababab"));
    expectEqual("", solution.longestPrefix("a"));
    expectEqual("aabaa", solution.longestPrefix("aabaabaa"));
}
""",
    versions=[
        dict(
            name='Compare every length',
            idea='Test each length from the longest to the shortest.',
            approach=r"""
**Brute force.** `std::string::compare` on two ranges compares both parts without copying them.

* Time: **O(n²)** — up to `n` comparisons of up to `n` letters.
* Space: **O(1)**
""",
            code=r"""
class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        int length = std::ssize(s) - 1;
        while (length > 0 && s.compare(0, length, s, s.size() - length, length) != 0) --length;
        return s.substr(0, length);
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  const n = s.length; A.step('Begin with the longest possible length.', A.chars('s', s)); let l = n - 1; for (; l; l--) { const p = s.slice(0, l), q = s.slice(n - l), o = p === q; A.step(`Length ${l}: ${p} and ${q} are ${o ? 'equal' : 'different'}.`, A.chars('prefix', s, { range: [0, l - 1], hl: Object.fromEntries([...Array(l).keys()].map(i => [i, o ? 'ok' : 'cur'])) }), A.chars('suffix', s, { range: [n - l, n - 1], hl: Object.fromEntries([...Array(l).keys()].map(i => [n - l + i, o ? 'ok' : 'cur'])) })); if (o) break; } A.step(l ? `Longest happy prefix: ${s.slice(0, l)}.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, l)), l ? 'ok' : 'bad'));
}
A.scenario('Only one letter', '"level"', () => run('level'));
A.scenario('Nothing fits', '"abcde"', () => run('abcde'));
""",
        ),
        dict(
            name='Rolling hash',
            idea='Grow the hashes of prefix and suffix by one letter at a time.',
            approach=r"""
**Two hashes.** The prefix gets its new letter at the end: multiply, then add. The suffix gets it in front: add the letter times a power. Equal hashes mark a candidate; it is confirmed by a real comparison.

* Time: **O(n)** — expected; each step is constant and false candidates are very rare. Strings with many borders need further comparisons.
* Space: **O(1)** — two hashes and one power.
""",
            code=r"""
class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        const long long mod = 1'000'000'007, base = 131;
        long long prefix = 0, suffix = 0, power = 1;
        int n = std::ssize(s), best = 0;
        for (int length = 1; length < n; ++length) {
            prefix = (prefix * base + s[length - 1]) % mod;
            suffix = (suffix + s[n - length] * power) % mod;
            power = power * base % mod;
            if (prefix == suffix && s.compare(0, length, s, n - length, length) == 0) best = length;
        }
        return s.substr(0, best);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const n = s.length, M = 10007, B = 31, v = c => c.charCodeAt(0) - 96; let p = 0, q = 0, w = 1, b = 0; A.step('Both hashes start at 0. (Shown with small numbers.)', A.chars('s', s)); for (let l = 1; l < n; l++) { p = (p * B + v(s[l - 1])) % M; q = (q + v(s[n - l]) * w) % M; w = w * B % M; const o = p === q; if (o) b = l; A.step(`Length ${l}: ${p} and ${q}${o ? ', equal' : ''}.`, A.chars('s', s, { hl: { ...Object.fromEntries([...Array(l).keys()].map(i => [n - 1 - i, 'alt'])), [l - 1]: o ? 'ok' : 'cur' } }), A.vars({ prefix: p, suffix: q, best: b })); } A.step(b ? `Longest happy prefix: ${s.slice(0, b)}.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, b)), b ? 'ok' : 'bad'));
}
A.scenario('Two candidates', '"ababab"', () => run('ababab'));
""",
        ),
        dict(
            name='Prefix function',
            idea='The last value of the KMP prefix function is exactly the length that is asked for.',
            approach=r"""
**Extend or fall back.** `border[i]` is the length of the longest prefix that also ends at index `i`. If the next letter continues the current border, it grows by one. Otherwise, try the next shorter one, which is the border of the border.

* Time: **O(n)** — every fall back is paid for by an earlier extension.
* Space: **O(n)** — the border lengths.
""",
            code=r"""
class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        std::vector<int> border(s.size());
        for (int i = 1, length = 0; i < std::ssize(s); ++i) {
            while (length > 0 && s[i] != s[length]) length = border[length - 1];
            if (s[i] == s[length]) ++length;
            border[i] = length;
        }
        return s.substr(0, border[std::ssize(s) - 1]);
    }
};
""",
            trace=r"""
function run(s) {
  const B = [0]; let l = 0; const V = (i, h) => [A.chars('s', s, { hl: h }), A.arr('border', B, { hl: { [i]: 'cur' } })]; A.step('A single letter has no border.', V(0, { 0: 'cur' })); for (let i = 1; i < s.length; i++) { const b = []; while (l && s[i] !== s[l]) { l = B[l - 1]; b.push(l); } const o = s[i] === s[l]; if (o) l++; B[i] = l; A.step(`Index ${i}, ${s[i]}: ${b.length ? `fall back to length ${b.join(', ')}, ` : ''}${o ? `the border grows to ${l}` : 'no border'}.`, V(i, { ...Object.fromEntries([...Array(l).keys()].flatMap(k => [[k, 'ok'], [i - k, 'alt']])), ...(l ? {} : { [i]: 'bad' }) })); } A.step(l ? `The prefix of length ${l} is also the suffix.` : 'There is no happy prefix.', A.text('Result', JSON.stringify(s.slice(0, l)), l ? 'ok' : 'bad'));
}
A.scenario('Overlapping prefix and suffix', '"ababab"', () => run('ababab'));
A.scenario('Falling back', '"aabaaab"', () => run('aabaaab'));
""",
        ),
    ],
)
