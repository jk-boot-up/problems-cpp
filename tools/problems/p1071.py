"""1071. Greatest Common Divisor of Strings"""

PROBLEM = dict(
    num=1071,
    slug='greatest-common-divisor-of-strings',
    title='Greatest Common Divisor of Strings',
    diff='Easy',
    topic='Math',
    spec=r"""
`t` divides `s` if `s` is `t` repeated some number of times. Return the largest string that divides both `str1` and `str2`, or `""`.

**Example**
```
"ABCABC", "ABC" → "ABC",   "ABABAB", "ABAB" → "AB",   "LEET", "CODE" → ""
```

**Constraints**
* `1 <= str1.length, str2.length <= 1000`; uppercase letters.
""",
    test=r"""
static GcdOfStrings solution;

static void divides(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.gcdOfStrings(a, b));
}

TEST(dividesTable) {
    divides("ABCABC", "ABC", "ABC");
    divides("ABABAB", "ABAB", "AB");
    divides("LEET", "CODE", "");
}
""",
    versions=[
        dict(
            name='Try all beginnings',
            idea='Test every beginning of the shorter text, the longest one first.',
            approach=r"""
**Brute force.** A beginning divides a text if its length fits and repeating it produces the text. The first beginning that divides both is the result.

* Time: **O(min(m, n) · (m + n))** — each candidate is compared with both texts.
* Space: **O(m + n)** — the repeated texts.
""",
            code=r"""
class GcdOfStrings {
public:
    std::string gcdOfStrings(const std::string& str1, const std::string& str2) {
        for (int length = std::min(static_cast<int>(str1.size()), static_cast<int>(str2.size())); length > 0;
             --length) {
            std::string part = str1.substr(0, length);
            if (divides(part, str1) && divides(part, str2)) return part;
        }
        return "";
    }

private:
    bool divides(const std::string& part, const std::string& text) {
        return std::ssize(text) % std::ssize(part) == 0 &&
               repeat(part, static_cast<int>(text.size()) / static_cast<int>(part.size())) == text;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const D = (p, t) => t.length % p.length === 0 && p.repeat(t.length / p.length) === t; A.step('Test the longest beginning first.', A.chars('str1', a), A.chars('str2', b)); for (let l = Math.min(a.length, b.length); l; l--) { const p = a.slice(0, l), x = D(p, a), y = D(p, b); A.step(`"${p}": ${x && y ? 'divides both texts' : !x && !y ? 'divides none of them' : `does not divide ${x ? 'str2' : 'str1'}`}.`, A.chars('str1', a, { range: [0, l - 1], hl: { 0: x ? 'ok' : 'bad' } }), A.chars('str2', b, { range: [0, l - 1], hl: { 0: y ? 'ok' : 'bad' } })); if (x && y) { A.step(`"${p}".`, A.text('Result', `"${p}"`, 'ok')); return; } } A.step('No common part exists.', A.text('Result', '""', 'bad'));
}
A.scenario('Common part', '"ABABAB" and "ABAB"', () => run('ABABAB', 'ABAB'));
A.scenario('Nothing in common', '"LEET" and "CODE"', () => run('LEET', 'CODE'));
""",
        ),
        dict(
            name='Concatenation check + gcd',
            idea='A common divisor exists only if s + t == t + s; then its length is gcd(|s|, |t|).',
            approach=r"""
**Commuting strings.** If both are repetitions of some base `x`, then `str1 + str2` and `str2 + str1` are the same string; the converse
also holds. In that case the largest base has length `gcd(|str1|, |str2|)`.

* Time: **O(m + n)** — one concatenation comparison plus a gcd.
* Space: **O(m + n)** — the concatenations.
""",
            code=r"""
class GcdOfStrings {
public:
    std::string gcdOfStrings(const std::string& str1, const std::string& str2) {
        if ((str1 + str2) != (str2 + str1)) return "";
        return str1.substr(0, gcd(static_cast<int>(str1.size()), static_cast<int>(str2.size())));
    }

private:
    static int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
""",
            trace=r"""
function run(a, b) {
  const ok = a + b === b + a;
  A.step(`Compare str1 + str2 with str2 + str1. They are equal only if both strings repeat the same base.`, A.chars('str1 + str2', a + b, { hl: Object.fromEntries([...a].map((_, i) => [i, 'sel'])) }), A.chars('str2 + str1', b + a, { hl: Object.fromEntries([...b].map((_, i) => [i, 'alt'])) }));
  if (!ok) { A.step('They differ, so no common divisor exists.', A.text('Result', '""', 'bad')); return; }
  const gcd = (x, y) => (y ? gcd(y, x % y) : x), g = gcd(a.length, b.length);
  A.step(`They match. The base length is gcd(${a.length}, ${b.length}) = ${g}.`, A.chars('str1', a, { hl: Object.fromEntries([...Array(g)].map((_, i) => [i, 'ok'])) }), A.text('Result', a.slice(0, g), 'ok'));
}
A.scenario('Common base', 'str1 = "ABABAB", str2 = "ABAB"', () => run('ABABAB', 'ABAB'));
A.scenario('None', 'str1 = "LEET", str2 = "CODE"', () => run('LEET', 'CODE'));
""",
        ),
    ],
)
