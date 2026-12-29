"""541. Reverse String II"""

PROBLEM = dict(
    num=541,
    slug='reverse-string-ii',
    title='Reverse String II',
    diff='Easy',
    topic='Strings',
    spec=r"""
For every `2k` letters from the start, reverse the first `k`. At the end, if fewer than `k` letters are left, reverse them all.

**Example**
```
"abcdefg", k = 2 → "bacdfeg"
"abcd", k = 2    → "bacd"
```

**Constraints**
* `1 <= s.length, k <= 10^4`
""",
    test=r"""
static ReverseStringTwo solution;

TEST(examples) {
    expectEqual("bacdfeg", solution.reverseStr("abcdefg", 2));
    expectEqual("bacd", solution.reverseStr("abcd", 2));
    expectEqual("cba", solution.reverseStr("abc", 5));
    expectEqual("abc", solution.reverseStr("abc", 1));
}
""",
    versions=[
        dict(
            name='Build the result piece by piece',
            idea='Append each piece of k letters, reversed for even pieces.',
            approach=r"""
**Alternate.** Cut the string into pieces of `k` letters. The pieces with an even number are appended in reverse, the others unchanged.

* Time: **O(n)** — each letter is appended once.
* Space: **O(n)** — the result.
""",
            code=r"""
class ReverseStringTwo {
public:
    std::string reverseStr(const std::string& s, int k) {
        std::string out;
        for (int from = 0, piece = 0; from < std::ssize(s); from += k, ++piece) {
            std::string part = s.substr(from, k);
            if (piece % 2 == 0) std::reverse(part.begin(), part.end());
            out += part;
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, k) {
  let o = ''; A.step(`Cut into pieces of ${k} letters.`, A.chars('s', s)); for (let f = 0, p = 0; f < s.length; f += k, p++) { const t = s.slice(f, f + k), r = p % 2 ? t : [...t].reverse().join(''); o += r; A.step(`Piece "${t}": ${p % 2 ? 'append it unchanged' : `append it reversed, "${r}"`}.`, A.chars('s', s, { range: [f, Math.min(f + k, s.length) - 1] }), A.chars('result', o)); } A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Two blocks', '"abcdefg", k = 2', () => run('abcdefg', 2));
""",
        ),
        dict(
            name='Reverse in blocks',
            idea='Jump forward by 2k and reverse the first k letters of each block.',
            approach=r"""
**Two pointers per block.** A block starts at `from`; its reversed part ends at `from + k - 1` or at the end of the string, whichever comes first.

* Time: **O(n)** — each letter moves at most once.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ReverseStringTwo {
public:
    std::string reverseStr(const std::string& s, int k) {
        std::string c = s;
        for (int from = 0; from < std::ssize(c); from += 2 * k) {
            for (int i = from, j = std::min(from + k, static_cast<int>(c.size())) - 1; i < j; ++i, --j) {
                std::swap(c[i], c[j]);
            }
        }
        return c;
    }
};
""",
            trace=r"""
function run(s, k) {
  const c = [...s]; A.step(`Blocks of ${2 * k} letters; reverse the first ${k} of each.`, A.chars('s', c)); for (let f = 0; f < c.length; f += 2 * k) { const e = Math.min(f + k, c.length); A.step(`Block from ${f}: reverse positions ${f} to ${e - 1}.`, A.chars('s', c, { range: [f, Math.min(f + 2 * k, c.length) - 1], hl: Object.fromEntries([...Array(e - f).keys()].map(i => [f + i, 'cur'])) })); for (let i = f, j = e - 1; i < j; i++, j--) { [c[i], c[j]] = [c[j], c[i]]; A.step(`Swap positions ${i} and ${j}.`, A.chars('s', c, { hl: { [i]: 'ok', [j]: 'ok' } })); } } A.step(`Result: "${c.join('')}".`, A.text('Result', c.join(''), 'ok'));
}
A.scenario('Two blocks', '"abcdefg", k = 2', () => run('abcdefg', 2));
A.scenario('Short rest', '"abcdefgh", k = 3', () => run('abcdefgh', 3));
""",
        ),
    ],
)
