"""316. Remove Duplicate Letters"""

PROBLEM = dict(
    num=316,
    slug='remove-duplicate-letters',
    title='Remove Duplicate Letters',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Remove duplicate letters from `s` so that every letter appears exactly once and the result is the smallest possible in alphabetical order.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 10^4`, lowercase letters
""",
    test=r"""
static RemoveDuplicateLetters solution;

TEST(examples) {
    expectEqual("abc", solution.removeDuplicateLetters("bcabc"));
    expectEqual("acdb", solution.removeDuplicateLetters("cbacdcbc"));
    expectEqual("a", solution.removeDuplicateLetters("aaa"));
    expectEqual("bac", solution.removeDuplicateLetters("bbcaac"));
}
""",
    versions=[
        dict(
            name='Pick the best first letter',
            idea='Choose the smallest letter after which every other letter still occurs, then solve the rest.',
            approach=r"""
**One letter at a time.** Scan until some letter is about to run out. The smallest letter seen so far can go first without losing anything. Remove it from the remaining text and repeat, at most 26
times.

* Time: **O(26 · n)** — one scan per output letter.
* Space: **O(n)** — the shortened string.
""",
            code=r"""
class RemoveDuplicateLetters {
public:
    std::string removeDuplicateLetters(std::string s) {
        std::string out;
        while (!s.empty()) {
            std::vector<int> left(128);
            for (char c : s) ++left[c];
            int best = 0;
            for (int i = 0; i < std::ssize(s); ++i) {
                if (s[i] < s[best]) best = i;
                if (--left[s[i]] == 0) break;
            }
            char c = s[best];
            out += c;
            s = replaceAll(s.substr(best + 1), std::string(1, c), "");
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  let out = ''; A.step('Find the smallest letter that can safely go first.', A.chars('remaining', s));
  while (s) { const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); let b = 0, i = 0; for (; i < s.length; i++) { if (s[i] < s[b]) b = i; if (!--c[s[i]]) break; } out += s[b]; A.step(`'${s[i]}' has no later copy, so stop there. The smallest letter up to it is '${s[b]}'.`, A.chars('remaining', s, { range: [0, i], hl: { [b]: 'ok', ...(i !== b ? { [i]: 'bad' } : {}) } }), A.text('result', out)); s = s.slice(b + 1).replaceAll(s[b], ''); }
  A.step(`Result: "${out}".`, A.text('Result', out, 'ok'));
}
A.scenario('A letter must stay', '"cbacdcbc"', () => run('cbacdcbc'));
""",
        ),
        dict(
            name='Greedy stack',
            idea='Drop a larger letter from the end of the result if it comes again later.',
            approach=r"""
**Rising stack with a safety check.** Build the result letter by letter. Skip letters already in it. Before adding a letter, pop the last one while it is larger *and* occurs again later,
because it can be added back after the smaller letter.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(1)** — at most 26 letters.
""",
            code=r"""
class RemoveDuplicateLetters {
public:
    std::string removeDuplicateLetters(const std::string& s) {
        std::vector<int> last(128);
        for (int i = 0; i < std::ssize(s); ++i) last[s[i]] = i;
        std::vector<bool> used(128);
        std::string out;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (used[c]) continue;
            while (!out.empty() && out.back() > c && last[out.back()] > i) {
                used[out.back()] = false;
                out.pop_back();
            }
            out += c;
            used[c] = true;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const last = {}, st = []; [...s].forEach((c, i) => (last[c] = i)); A.step('Note where each letter occurs last.', A.chars('s', s), A.map('last index', last));
  [...s].forEach((c, i) => { if (st.includes(c)) { A.step(`'${c}' is already used: skip.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('result', st)); return; } const p = []; while (st.length && st.at(-1) > c && last[st.at(-1)] > i) p.push(st.pop()); st.push(c); A.step(`${p.length ? `Drop ${p.map(x => `'${x}'`).join(', ')}: larger than '${c}' and coming again. ` : ''}Add '${c}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('result', st)); });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('Small first', '"bcabc"', () => run('bcabc'));
A.scenario('A letter must stay', '"cbacdcbc"', () => run('cbacdcbc'));
""",
        ),
    ],
)
