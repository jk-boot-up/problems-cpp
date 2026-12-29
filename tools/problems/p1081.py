"""1081. Smallest Subsequence of Distinct Characters"""

PROBLEM = dict(
    num=1081,
    slug='smallest-subsequence-of-distinct-characters',
    title='Smallest Subsequence of Distinct Characters',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
Return the smallest subsequence of `s` (alphabetically) that contains every distinct character of `s` exactly once.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 1000`, lowercase letters
""",
    test=r"""
static SmallestDistinctSubsequence solution;

TEST(examples) {
    expectEqual("abc", solution.smallestSubsequence("bcabc"));
    expectEqual("acdb", solution.smallestSubsequence("cbacdcbc"));
    expectEqual("letcod", solution.smallestSubsequence("leetcode"));
    expectEqual("z", solution.smallestSubsequence("zzz"));
}
""",
    versions=[
        dict(
            name='Try all subsequences',
            idea='Build every subsequence without repeated letters and keep the smallest complete one.',
            approach=r"""
**Take or skip.** At each position, skip the letter, or take it if it is not used yet. At the end compare the complete results.

* Time: **O(n · 2^n)** — two choices per position, and comparing results.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class SmallestDistinctSubsequence {
    std::string best;

public:
    std::string smallestSubsequence(const std::string& s) {
        best.clear();
        std::set<char> letters(s.begin(), s.end());
        choose(s, 0, "", std::ssize(letters));
        return best;
    }

private:
    void choose(const std::string& s, int i, const std::string& taken, int need) {
        if (std::ssize(taken) == need) {
            if (best.empty() || taken < best) best = taken;
            return;
        }
        if (i == std::ssize(s)) return;
        if (taken.find(s[i]) == std::string::npos) choose(s, i + 1, taken + s[i], need);
        choose(s, i + 1, taken, need);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  const need = new Set(s).size; let best = null; A.step(`Collect subsequences with all ${need} letters.`, A.chars('s', s));
  (function f(i, t) { if (t.length === need) { const w = t.map(k => s[k]).join(''), b = best === null || w < best; if (b) best = w; A.step(`"${w}"${b ? ' is the smallest so far' : ''}.`, A.chars('s', s, { hl: Object.fromEntries(t.map(k => [k, b ? 'ok' : 'sel'])) }), A.vars({ best })); return; } if (i === s.length) return; if (!t.some(k => s[k] === s[i])) f(i + 1, [...t, i]); f(i + 1, t); })(0, []);
  A.step(`Smallest: "${best}".`, A.text('Result', best, 'ok'));
}
A.scenario('Short word', '"bcabc"', () => run('bcabc'));
""",
        ),
        dict(
            name='Greedy stack',
            idea='Keep the result rising; a larger letter may leave only if another copy of it is still to come.',
            approach=r"""
**Count what is left.** Go through `s` with the number of copies still ahead for each letter. Skip letters already in the result. Before adding a letter, remove larger ones from the end of the result as long as they appear again later.

* Time: **O(n)** — each letter is added and removed at most once per copy.
* Space: **O(1)** — 26 counters and at most 26 letters.
""",
            code=r"""
class SmallestDistinctSubsequence {
public:
    std::string smallestSubsequence(const std::string& s) {
        std::vector<int> ahead(26);
        for (char c : s) ++ahead[c - 'a'];
        std::string stack(26, '\0');
        int size = 0, used = 0;
        for (char c : s) {
            --ahead[c - 'a'];
            if (((used >> (c - 'a')) & 1) == 1) continue;
            while (size > 0 && stack[size - 1] > c && ahead[stack[size - 1] - 'a'] > 0)
                used ^= 1 << (stack[--size] - 'a');
            stack[size++] = c;
            used |= 1 << (c - 'a');
        }
        return stack.substr(0, size);
    }
};
""",
            trace=r"""
function run(s) {
  const c = {}; [...s].forEach(x => (c[x] = (c[x] || 0) + 1)); const st = []; A.step('Count the copies of each letter.', A.chars('s', s), A.map('still ahead', c));
  [...s].forEach((x, i) => { c[x]--; if (st.includes(x)) { A.step(`'${x}' is in the result already.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.map('still ahead', c), A.stack('result', st)); return; } const p = []; while (st.length && st.at(-1) > x && c[st.at(-1)] > 0) p.push(st.pop()); const k = st.length && st.at(-1) > x; st.push(x); A.step(`${p.length ? `Remove ${p.join(', ')}: larger and still ahead. ` : k ? `'${st.at(-2)}' is larger but has no copy left, so it stays. ` : ''}Add '${x}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('still ahead', c), A.stack('result', st)); });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('LeetCode example', '"cbacdcbc"', () => run('cbacdcbc'));
A.scenario('Word with few repeats', '"leetcode"', () => run('leetcode'));
""",
        ),
    ],
)
