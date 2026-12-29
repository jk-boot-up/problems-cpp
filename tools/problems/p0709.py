"""709. To Lower Case"""

PROBLEM = dict(
    num=709,
    slug='to-lower-case',
    title='To Lower Case',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return `s` with every uppercase letter replaced by its lowercase version.

**Example**
```
"Hello" → "hello",   "LOVELY" → "lovely"
```

**Constraints**
* `1 <= s.length <= 100`; printable ASCII.
""",
    test=r"""
static ToLowerCase solution;

static void lowers(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.toLowerCase(s));
}

TEST(lowersTable) {
    lowers("Hello", "hello");
    lowers("here", "here");
    lowers("LOVELY", "lovely");
    lowers("A1-Z", "a1-z");
}
""",
    versions=[
        dict(
            name='Search in the alphabet',
            idea='Look up each letter in the large alphabet and take its partner.',
            approach=r"""
**Two alphabets.** This does not need to know how letters are stored. Characters that do not occur among the capital letters stay as they are.

* Time: **O(n)** — at most 26 comparisons per letter.
* Space: **O(n)** — the result.
""",
            code=r"""
class ToLowerCase {
public:
    std::string toLowerCase(const std::string& s) {
        std::string large = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        std::string small = "abcdefghijklmnopqrstuvwxyz";
        std::string out;
        for (char c : s) {
            int i = static_cast<int>(large.find(c));
            out += i < 0 ? c : small[i];
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; let o = ''; A.step('Look up each character.', A.chars('s', s), A.chars('capital letters', L)); [...s].forEach((c, i) => { const k = L.indexOf(c); o += k < 0 ? c : L[k].toLowerCase(); A.step(k < 0 ? `${c} is no capital letter: keep it.` : `${c} is at ${k}: write ${o.at(-1)}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('capital letters', L, { hl: k < 0 ? {} : { [k]: 'ok' } }), A.chars('out', o, { hl: { [i]: 'ok' } })); }); A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('Mixed letters', '"HeLLo"', () => run('HeLLo'));
A.scenario('Other characters', '"A1-Z"', () => run('A1-Z'));
""",
        ),
        dict(
            name='Character arithmetic',
            idea='Upper-case letters A–Z sit exactly 32 code points below their lower-case versions.',
            approach=r"""
**ASCII offset.** For each character in `'A'..'Z'`, add 32 (`'a' - 'A'`); leave others alone.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class ToLowerCase {
public:
    std::string toLowerCase(const std::string& s) {
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] >= 'A' && a[i] <= 'Z') a[i] = static_cast<char>(a[i] + ('a' - 'A'));
        }
        return a;
    }
};
""",
            trace=r"""
function run(s) {
  const a = [...s];
  a.forEach((c, i) => { const up = c >= 'A' && c <= 'Z'; if (up) a[i] = String.fromCharCode(c.charCodeAt(0) + 32); A.step(up ? `'${c}' (${c.charCodeAt(0)}) + 32 = '${a[i]}' (${a[i].charCodeAt(0)}).` : `'${c}' is not an uppercase letter.`, A.chars('s', a.join(''), { hl: { [i]: up ? 'ok' : 'dim' } })); });
  A.step(`Result: "${a.join('')}".`, A.text('Result', a.join(''), 'ok'));
}
A.scenario('Mixed case', 's = "HeLLo"', () => run('HeLLo'));
""",
        ),
    ],
)
