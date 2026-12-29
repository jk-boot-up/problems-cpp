"""389. Find the Difference"""

PROBLEM = dict(
    num=389,
    slug='find-the-difference',
    title='Find the Difference',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
`t` is `s` shuffled with one extra letter added. Return that letter.

**Example**
```
s = "abcd", t = "abcde" → 'e',   s = "", t = "y" → 'y'
```

**Constraints**
* `0 <= s.length <= 1000`; `t.length == s.length + 1`
""",
    test=r"""
static FindTheDifference solution;

TEST(examples) {
    expectEqual('e', solution.findTheDifference("abcd", "abcde"));
    expectEqual('y', solution.findTheDifference("", "y"));
    expectEqual('a', solution.findTheDifference("a", "aa"));
}
""",
    versions=[
        dict(
            name='Sort both texts',
            idea='The first difference in the sorted texts is the added letter.',
            approach=r"""
**Comparison after sorting.** If all letters of `s` agree, the last letter of `t` is the new one.

* Time: **O(n log n)** — two sorts.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        std::string a = s;
        std::string b = t;
        std::sort(a.begin(), a.end());
        std::sort(b.begin(), b.end());
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i] != b[i]) return b[i];
        return b.back();
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, t) {
  A.step('The texts before sorting.', A.chars('s', s || ' '), A.chars('t', t)); const a = [...s].sort(), b = [...t].sort(); A.step('Sort both.', A.chars('s', a.length ? a : ' '), A.chars('t', b)); for (let i = 0; i < b.length; i++) { const o = a[i] === b[i]; A.step(o ? `Both have ${b[i]}.` : i < a.length ? `${b[i]} instead of ${a[i]}: the added letter.` : `Only ${b[i]} is left: the added letter.`, A.chars('s', a.length ? a : ' ', { hl: i < a.length ? { [i]: o ? 'ok' : 'bad' } : {} }), A.chars('t', b, { hl: { [i]: o ? 'ok' : 'cur' } })); if (!o) { A.step(`${b[i]}.`, A.text('Result', b[i], 'ok')); return; } }
}
A.scenario('Added e', '"dfa" and "faed"', () => run('dfa', 'faed'));
A.scenario('Last letter', '"abc" and "cbae"', () => run('abc', 'cbae'));
""",
        ),
        dict(
            name='Count the letters',
            idea='Count up for t and down for s; one counter stays at 1.',
            approach=r"""
**Counters.** All letters of `s` cancel the same letters of `t`.

* Time: **O(n)** — one pass over each text.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        std::vector<int> count(26);
        for (char c : t) ++count[c - 'a'];
        for (char c : s) --count[c - 'a'];
        char c = 'a';
        while (count[c - 'a'] == 0) ++c;
        return c;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s, t) {
  const C = {}; A.step('Count the letters of t.', A.chars('s', s || ' '), A.chars('t', t)); [...t].forEach((c, i) => { C[c] = (C[c] || 0) + 1; A.step(`${c} in t: up to ${C[c]}.`, A.chars('t', t, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); [...s].forEach((c, i) => { C[c]--; A.step(`${c} in s: down to ${C[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); const r = Object.keys(C).find(c => C[c]); A.step(`Only ${r} is left.`, A.map('count', C, { hl: r }), A.text('Result', r, 'ok'));
}
A.scenario('Added e', '"abc" and "cbae"', () => run('abc', 'cbae'));
A.scenario('Letter occurs already', '"aa" and "aaa"', () => run('aa', 'aaa'));
""",
        ),
        dict(
            name='XOR of characters',
            idea='XOR every character of both strings; all pairs cancel and the added letter remains.',
            approach=r"""
**XOR.** Every letter of `s` appears in `t` too and cancels; the extra letter survives.

* Time: **O(n)** — one pass over each string.
* Space: **O(1)** — one accumulator.
""",
            code=r"""
class FindTheDifference {
public:
    char findTheDifference(const std::string& s, const std::string& t) {
        int x = 0;
        for (char c : s) x ^= c;
        for (char c : t) x ^= c;
        return static_cast<char>(x);
    }
};
""",
            trace=r"""
function run(s, t) {
  let x = 0;
  [...s + t].forEach((c, i) => { x ^= c.charCodeAt(0); A.step(`XOR '${c}' (${c.charCodeAt(0)}): accumulator ${x}${x >= 97 && x <= 122 ? ` ('${String.fromCharCode(x)}')` : ''}.`, A.chars('s + t', s + t, { hl: { [i]: 'cur' } }), A.vars({ acc: x })); });
  A.step(`Pairs cancelled; '${String.fromCharCode(x)}' is the extra letter.`, A.text('Result', String.fromCharCode(x), 'ok'));
}
A.scenario('Extra e', 's = "abc", t = "cbae"', () => run('abc', 'cbae'));
""",
        ),
    ],
)
