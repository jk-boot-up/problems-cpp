"""1930. Unique Length-3 Palindromic Subsequences"""

PROBLEM = dict(
    num=1930,
    slug='unique-length-3-palindromic-subsequences',
    title='Unique Length-3 Palindromic Subsequences',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return how many different palindromes of length 3 are subsequences of `s`.

**Example**
```
"aabca"   → 3   (aba, aaa, aca)
"adc"     → 0
"bbcbaba" → 4
```

**Constraints**
* `3 <= s.length <= 10^5`, lowercase letters
""",
    test=r"""
static PalindromicSubsequences solution;

TEST(examples) {
    expectEqual(3, solution.countPalindromicSubsequence("aabca"));
    expectEqual(0, solution.countPalindromicSubsequence("adc"));
    expectEqual(4, solution.countPalindromicSubsequence("bbcbaba"));
    expectEqual(1, solution.countPalindromicSubsequence("aaaa"));
}
""",
    versions=[
        dict(
            name='First and last occurrence',
            idea='For each outer letter, count the different letters between its first and last occurrence.',
            approach=r"""
**Outer letter first.** The widest possible frame contains all possible middle letters. There are only 26 frames.

* Time: **O(26 · n)** — one pass per letter.
* Space: **O(1)** — a mask of 26 bits.
""",
            code=r"""
class PalindromicSubsequences {
public:
    int countPalindromicSubsequence(const std::string& s) {
        int total = 0;
        for (char c = 'a'; c <= 'z'; ++c) {
            int first = static_cast<int>(s.find(c)), last = static_cast<int>(s.rfind(c)), middle = 0;
            for (int i = first + 1; i < last; ++i) middle |= 1 << (s[i] - 'a');
            total += std::popcount(static_cast<unsigned>(middle));
        }
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  let t = 0; A.step('Frame the text with each letter.', A.chars('s', s)); for (const c of [...new Set(s)].sort()) { const f = s.indexOf(c), l = s.lastIndexOf(c), m = [...new Set(s.slice(f + 1, l))].sort(); const n = l - f > 1 ? m.length : 0; t += n; A.step(f === l ? `${c} occurs only once.` : `${c} from ${f} to ${l}: ${n ? `inside are ${m.join(', ')}` : 'nothing inside'}.`, A.chars('s', s, { range: [f, l], hl: { [f]: 'ok', [l]: 'ok' } }), A.arr('palindromes', n ? m.map(x => c + x + c) : [], { noIdx: true }), A.vars({ total: t })); } A.step('All other letters do not occur.', A.vars({ total: t })); A.step(`${t} different palindromes.`, A.text('Result', t, 'ok'));
}
A.scenario('Three palindromes', '"aabca"', () => run('aabca'));
A.scenario('Repeated palindromes', '"bbcbaba"', () => run('bbcbaba'));
""",
        ),
        dict(
            name='Letters on both sides',
            idea='For each middle position, every letter that occurs both left and right gives a palindrome.',
            approach=r"""
**Sets as bits.** `left` holds the letters before the middle, `right` those after it. Counters tell when a letter disappears from the right side. For the middle letter `c`, all letters of `left & right` can be the outer ones; collect them in `outer[c]`, so that repeated palindromes count once.

* Time: **O(n)** — constant work per position.
* Space: **O(1)** — 26 counters and masks.
""",
            code=r"""
class PalindromicSubsequences {
public:
    int countPalindromicSubsequence(const std::string& s) {
        std::vector<int> count(26);
        std::vector<int> outer(26);
        int left = 0, right = 0;
        for (char c : s) {
            ++count[c - 'a'];
            right |= 1 << (c - 'a');
        }
        for (char c : s) {
            int i = c - 'a';
            if (--count[i] == 0) right &= ~(1 << i);
            outer[i] |= left & right;
            left |= 1 << i;
        }
        int total = 0;
        for (int mask : outer) total += std::popcount(static_cast<unsigned>(mask));
        return total;
    }
};
""",
            trace=r"""
function run(s) {
  const O = {}, U = x => [...new Set(x)].sort(); let t = 0; A.step('Each position is the middle once.', A.chars('s', s)); [...s].forEach((c, i) => { const l = U(s.slice(0, i)), r = U(s.slice(i + 1)), b = l.filter(x => r.includes(x)), o = new Set(O[c] ? O[c].split(' ') : []), n = b.filter(x => !o.has(x)); n.forEach(x => o.add(x)); t += n.length; if (o.size) O[c] = [...o].join(' '); A.step(`Middle ${c}: ${b.length ? `${b.join(', ')} on both sides` : 'no letter on both sides'}${b.length ? (n.length ? `, new: ${n.map(x => x + c + x).join(', ')}` : ', nothing new') : ''}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ left: l.join(' ') || '∅', right: r.join(' ') || '∅', total: t }), A.map('outer letters by middle', O, { hl: c })); }); A.step(`${t} different palindromes.`, A.text('Result', t, 'ok'));
}
A.scenario('Three palindromes', '"aabca"', () => run('aabca'));
A.scenario('Repeated palindromes', '"bbcbaba"', () => run('bbcbaba'));
""",
        ),
    ],
)
