"""2390. Removing Stars From a String"""

PROBLEM = dict(
    num=2390,
    slug='removing-stars-from-a-string',
    title='Removing Stars From a String',
    diff='Medium',
    topic='Stack',
    spec=r"""
Each `*` in `s` removes itself and the closest non-star character to its left. Return the string after all stars are processed (the input
always allows this).

**Example**
```
"leet**cod*e" → "lecoe",   "erase*****" → ""
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static RemovingStars solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.removeStars(s));
}

TEST(removesTable) {
    removes("leet**cod*e", "lecoe");
    removes("erase*****", "");
    removes("abc", "abc");
}
""",
    versions=[
        dict(
            name='Stack via string',
            idea='Treat the result as a stack: letters push, each star pops the closest letter on its left.',
            approach=r"""
**Stack.** Append letters to a `std::string`; for a star, delete its last character.

* Time: **O(n)** — O(1) per character.
* Space: **O(n)** — the builder.
""",
            code=r"""
class RemovingStars {
public:
    std::string removeStars(const std::string& s) {
        std::string sb;
        for (char c : s) {
            if (c == '*') sb.pop_back();
            else sb += c;
        }
        return sb;
    }
};
""",
            trace=r"""
function run(s) {
  const st = [];
  [...s].forEach((c, i) => { if (c === '*') { const g = st.pop(); A.step(`'*' removes '${g}'.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('result', st)); } else { st.push(c); A.step(`Push '${c}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('result', st)); } });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('Classic', 's = "leet**cod*e"', () => run('leet**cod*e'));
""",
        ),
        dict(
            name='Read from the end',
            idea='Count the stars and skip as many letters.',
            approach=r"""
**Backwards.** Seen from the right, a star comes before the letter it removes. So each letter knows immediately whether it stays, and no written letter has to be deleted.

* Time: **O(n)** — one pass; reversing takes the same.
* Space: **O(n)** — the result.
""",
            code=r"""
class RemovingStars {
public:
    std::string removeStars(const std::string& s) {
        std::string out;
        int stars = 0;
        for (int i = std::ssize(s) - 1; i >= 0; --i) {
            if (s[i] == '*') ++stars;
            else if (stars > 0) --stars;
            else out += s[i];
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let k = 0, o = ''; const H = {}; A.step('Begin at the end.', A.chars('s', s)); for (let i = s.length - 1; i >= 0; i--) { let m; if (s[i] === '*') { k++; H[i] = 'alt'; m = 'A star: one more letter must go'; } else if (k) { k--; H[i] = 'bad'; m = `${s[i]} is removed by a star`; } else { o = s[i] + o; H[i] = 'ok'; m = `${s[i]} stays`; } A.step(`${m}.`, A.chars('s', s, { hl: { ...H } }), A.chars('kept', o || ' '), A.vars({ stars: k })); } A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('Stars inside', '"leet**cod*e"', () => run('leet**cod*e'));
A.scenario('Everything goes', '"erase*****"', () => run('erase*****'));
""",
        ),
    ],
)
