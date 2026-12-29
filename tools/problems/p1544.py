"""1544. Make The String Great"""

PROBLEM = dict(
    num=1544,
    slug='make-the-string-great',
    title='Make The String Great',
    diff='Easy',
    topic='Stack',
    spec=r"""
A string is **good** if no two adjacent characters are the same letter in different cases (like `"aA"`). Repeatedly remove such adjacent
pairs and return the resulting string (possibly empty).

**Example**
```
"leEeetcode" → "leetcode"
"abBAcC"     → ""
"s"          → "s"
```

**Constraints**
* `1 <= s.length <= 100`, English letters
""",
    test=r"""
static MakeStringGreat solution;

TEST(examples) {
    expectEqual("leetcode", solution.makeGood("leEeetcode"));
    expectEqual("", solution.makeGood("abBAcC"));
    expectEqual("s", solution.makeGood("s"));
    expectEqual("aa", solution.makeGood("aa"));
    expectEqual("", solution.makeGood("PpXxPxXp"));
}
""",
    versions=[
        dict(
            name='Remove one pair after the other',
            idea='Search a bad pair, delete it and begin again.',
            approach=r"""
**Direct translation.** The two letters of a bad pair differ by exactly 32 in the character table. After a deletion, a new pair can arise, so the search begins at the front again.

* Time: **O(n²)** — up to `n / 2` deletions, each after a search.
* Space: **O(n)** — the changeable text.
""",
            code=r"""
class MakeStringGreat {
public:
    std::string makeGood(const std::string& s) {
        std::string text = s;
        int i = 1;
        while (i < std::ssize(text)) {
            if (std::abs(text[i] - text[i - 1]) == 32) {
                text.erase(i - 1, i + 1 - (i - 1));
                i = 1;
            } else {
                ++i;
            }
        }
        return text;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Search the same letter in both sizes side by side.', A.chars('text', s)); for (;;) { const i = [...s].findIndex((c, k) => k && Math.abs(c.charCodeAt(0) - s.charCodeAt(k - 1)) === 32); if (i < 0) break; A.step(`${s[i - 1]} and ${s[i]} are a bad pair.`, A.chars('text', s, { hl: { [i - 1]: 'bad', [i]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step('Delete them and begin again.', A.chars('text', s || ' ')); } A.step('No bad pair is left.', A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('New pairs arise', '"abBAcC"', () => run('abBAcC'));
A.scenario('One pair', '"leEeetcode"', () => run('leEeetcode'));
""",
        ),
        dict(
            name='Stack of letters',
            idea='Use the output as a stack; drop the top whenever the next letter is the same letter in the other case.',
            approach=r"""
**Stack.** Read characters left to right. If the next one and the top of the stack differ exactly by the case offset (`|a - b| == 32`),
pop; otherwise push. Removing a pair can expose a new pair, which the stack handles automatically.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MakeStringGreat {
public:
    std::string makeGood(const std::string& s) {
        std::string stack;
        for (char c : s) {
            int n = std::ssize(stack);
            if (n > 0 && std::abs(stack[n - 1] - c) == 'a' - 'A') stack.resize(n - 1);
            else stack += c;
        }
        return stack;
    }
};
""",
            trace=r"""
function run(s) {
  const st = [];
  A.step('Push letters; a letter that is the other-case twin of the top cancels it.', A.chars('s', s), A.stack('stack', st));
  [...s].forEach((c, i) => {
    const top = st[st.length - 1];
    if (top !== undefined && top !== c && top.toLowerCase() === c.toLowerCase()) { st.pop(); A.step(`'${c}' and '${top}' are the same letter in different cases: remove both.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('stack', st)); }
    else { st.push(c); A.step(`Push '${c}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('stack', st)); }
  });
  A.step(`Result: "${st.join('')}".`, A.text('Result', `"${st.join('')}"`, 'ok'));
}
A.scenario('Cascade', '"abBAcC"', () => run('abBAcC'));
A.scenario('One pair', '"leEeetcode"', () => run('leEeetcode'));
""",
        ),
    ],
)
