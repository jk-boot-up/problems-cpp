"""2434. Using a Robot to Print the Lexicographically Smallest String"""

PROBLEM = dict(
    num=2434,
    slug='using-a-robot-to-print-the-lexicographically-smallest-string',
    title='Using a Robot to Print the Lexicographically Smallest String',
    diff='Medium',
    topic='Stack',
    spec=r"""
A robot holds an empty string `t`. It can take the first character of `s` and append it to `t`, or take the last character of `t` and write it on paper. Continue until both are empty. Return the smallest string (alphabetically) that can be written.

**Example**
```
"zza"  → "azz"
"bac"  → "abc"
"bdda" → "addb"
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static RobotWithString solution;

TEST(examples) {
    expectEqual("azz", solution.robotWithString("zza"));
    expectEqual("abc", solution.robotWithString("bac"));
    expectEqual("addb", solution.robotWithString("bdda"));
    expectEqual("a", solution.robotWithString("a"));
}
""",
    versions=[
        dict(
            name='Rescan the rest every time',
            idea='Same greedy choice, but look through the remaining string to find its smallest letter.',
            approach=r"""
**Plain greedy.** After each push, scan the rest of `s` for its minimum and pop while the top is not larger.

* Time: **O(n²)** — one scan per character.
* Space: **O(n)** — the stack.
""",
            code=r"""
class RobotWithString {
public:
    std::string robotWithString(const std::string& s) {
        std::stack<char> stack;
        std::string paper;
        for (int i = 0; i < std::ssize(s); ++i) {
            stack.push(s[i]);
            char min = '{';  // just after 'z'
            for (int j = i + 1; j < std::ssize(s); ++j) min = static_cast<char>(std::min<int>(min, s[j]));
            while (!stack.empty() && stack.top() <= min) {
                paper += stack.top();
                stack.pop();
            }
        }
        return paper;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const st = []; let p = ''; A.step('After every letter, scan everything that is left.', A.chars('s', s));
  [...s].forEach((c, i) => { st.push(c); let m = -1; for (let j = i + 1; j < s.length; j++) if (m < 0 || s[j] < s[m]) m = j; let w = ''; while (st.length && (m < 0 || st.at(-1) <= s[m])) w += st.pop(); p += w; A.step(`Take '${c}'. ${m < 0 ? 'Nothing is left' : `Scan finds '${s[m]}'`}, so ${w ? `write "${w}"` : 'wait'}.`, A.chars('s', s, { ...(i + 1 < s.length ? { range: [i + 1, s.length - 1] } : {}), hl: { [i]: 'cur', ...(m >= 0 ? { [m]: 'alt' } : {}) } }), A.stack('robot', st), A.text('paper', p)); });
  A.step(`Written: "${p}".`, A.text('Result', p, 'ok'));
}
A.scenario('Print in between', '"bacdb"', () => run('bacdb'));
""",
        ),
        dict(
            name='Stack and smallest letter ahead',
            idea="Print the top of the robot's string as soon as nothing smaller is still to come.",
            approach=r"""
**Look ahead.** `t` is a stack. Push the next character. Then, while the top is not larger than the smallest character still in `s`, writing it now is the best choice. Counts of the remaining letters give that
smallest character; it only moves up the alphabet.

* Time: **O(n + 26)** — each character is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class RobotWithString {
public:
    std::string robotWithString(const std::string& s) {
        std::vector<int> left(27);
        for (char c : s) ++left[c - 'a'];
        left[26] = 1;
        std::string stack;
        std::string paper;
        int min = 0;
        for (char c : s) {
            stack += c;
            --left[c - 'a'];
            while (left[min] == 0) ++min;
            while (!stack.empty() && stack.back() - 'a' <= min) {
                paper += stack.back();
                stack.pop_back();
            }
        }
        return paper;
    }
};
""",
            trace=r"""
function run(s) {
  const st = []; let p = ''; A.step('Push letters. Write the top when nothing smaller is still ahead.', A.chars('s', s), A.stack('robot', st));
  [...s].forEach((c, i) => { st.push(c); const r = [...s.slice(i + 1)].sort()[0]; A.step(`Take '${c}'. Smallest letter ahead: ${r ? `'${r}'` : 'none'}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('robot', st), A.text('paper', p)); let w = ''; while (st.length && (!r || st.at(-1) <= r)) w += st.pop(); if (w) { p += w; A.step(`Write "${w}"${r ? ': nothing smaller will come' : ': nothing is left to wait for'}.`, A.chars('s', s, { hl: { [i]: 'sel' } }), A.stack('robot', st), A.text('paper', p)); } });
  A.step(`Written: "${p}".`, A.text('Result', p, 'ok'));
}
A.scenario('Wait for the a', '"bdda"', () => run('bdda'));
A.scenario('Print in between', '"bacdb"', () => run('bacdb'));
""",
        ),
    ],
)
