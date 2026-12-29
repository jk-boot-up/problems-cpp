"""2131. Longest Palindrome by Concatenating Two Letter Words"""

PROBLEM = dict(
    num=2131,
    slug='longest-palindrome-by-concatenating-two-letter-words',
    title='Longest Palindrome by Concatenating Two Letter Words',
    diff='Medium',
    topic='Greedy',
    spec=r"""
All words have two letters. Choose some of them and join them in any order to get the longest possible palindrome; each can be used once. Return its length.

**Example**
```
["lc","cl","gg"]                → 6   ("lcggcl")
["ab","ty","yt","lc","cl","ab"] → 8
["cc","ll","xx"]                → 2
```

**Constraints**
* `1 <= words.length <= 10^5`
""",
    test=r"""
static PalindromeFromWords solution;

TEST(examples) {
    expectEqual(6, solution.longestPalindrome({"lc", "cl", "gg"}));
    expectEqual(8, solution.longestPalindrome({"ab", "ty", "yt", "lc", "cl", "ab"}));
    expectEqual(2, solution.longestPalindrome({"cc", "ll", "xx"}));
    expectEqual(6, solution.longestPalindrome({"aa", "aa", "aa"}));
    expectEqual(0, solution.longestPalindrome({"ab", "ab"}));
}
""",
    versions=[
        dict(
            name='Search a partner',
            idea='For each unused word, look for its reverse further right.',
            approach=r"""
**Marking.** Mark both words as used when a pair is found. Any unused twin word can be the middle.

* Time: **O(n²)** — a search per word.
* Space: **O(n)** — the marks.
""",
            code=r"""
class PalindromeFromWords {
public:
    int longestPalindrome(const std::vector<std::string>& words) {
        int n = std::ssize(words), length = 0, middle = 0;
        std::vector<bool> used(n);
        for (int i = 0; i < n; ++i) {
            if (used[i]) continue;
            const std::string& w = words[i];
            for (int j = i + 1; j < n && !used[i]; ++j) {
                if (used[j] || w[0] != words[j][1] || w[1] != words[j][0]) continue;
                used[i] = used[j] = true;
                length += 4;
            }
            if (!used[i] && w[0] == w[1]) middle = 2;
        }
        return length + middle;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(W) {
  const U = {}; let s = 0, m = 0; A.step('Look for a partner for each word.', A.arr('words', W)); W.forEach((w, i) => { if (U[i]) return; let k = -1; for (let j = i + 1; j < W.length && k < 0; j++) if (!U[j] && W[j] === w[1] + w[0]) k = j; if (k >= 0) { U[i] = U[k] = 'ok'; s += 4; } else if (w[0] === w[1]) m = 2; A.step(k >= 0 ? `${w} pairs with ${W[k]} at index ${k}.` : `${w} has no partner${w[0] === w[1] ? ', but can stand in the middle' : ''}.`, A.arr('words', W, { hl: { ...U, ...(k < 0 ? { [i]: w[0] === w[1] ? 'alt' : 'bad' } : {}) } }), A.vars({ pairs: s, middle: m })); }); A.step(`Length ${s} + ${m} = ${s + m}.`, A.text('Result', s + m, 'ok'));
}
A.scenario('Pairs only', '6 words', () => run(['ab', 'ty', 'yt', 'lc', 'cl', 'ab']));
""",
        ),
        dict(
            name='Table of waiting words',
            idea='Each word either finds its waiting mirror word or waits itself.',
            approach=r"""
**Pairs outside, one twin in the middle.** A word and its reverse go to opposite sides and add 4. This also holds for two equal twins like `gg`. In the end, one unpaired twin word may stand in the middle and adds 2. A 26 × 26 table counts the waiting words.

* Time: **O(n)** — one table access per word.
* Space: **O(1)** — 676 counters.
""",
            code=r"""
class PalindromeFromWords {
public:
    int longestPalindrome(const std::vector<std::string>& words) {
        std::vector<std::vector<int>> waiting(26, std::vector<int>(26));
        int length = 0, twins = 0;
        for (const std::string& w : words) {
            int a = w[0] - 'a', b = w[1] - 'a';
            if (waiting[b][a] > 0) {
                --waiting[b][a];
                length += 4;
                if (a == b) --twins;
            } else {
                ++waiting[a][b];
                if (a == b) ++twins;
            }
        }
        return length + (twins > 0 ? 2 : 0);
    }
};
""",
            trace=r"""
function run(W) {
  const M = {}, L = [], R = []; let s = 0; const V = h => [A.arr('words', W, { noIdx: true, hl: h }), A.map('waiting', M)]; A.step('Each word looks for its mirror word.', V({})); W.forEach((w, i) => { const r = w[1] + w[0]; if (M[r]) { if (!--M[r]) delete M[r]; s += 4; L.push(r); R.unshift(w); A.step(`${w}: ${r} is waiting, put both on opposite sides.`, V({ [i]: 'ok' }), A.text('palindrome', `${L.join('')} … ${R.join('')}`), A.vars({ length: s })); } else { M[w] = (M[w] || 0) + 1; A.step(`${w}: no ${r} is waiting, so it waits.`, V({ [i]: 'cur' }), A.vars({ length: s })); } }); const t = Object.keys(M).find(w => w[0] === w[1]); if (t) { s += 2; A.step(`${t} can stand in the middle.`, V({}), A.vars({ length: s })); } const p = L.join('') + (t || '') + R.join(''); A.step(`Length ${s}${p ? `: ${p}` : ''}.`, A.text('Result', s, 'ok'));
}
A.scenario('Twin word in the middle', '["lc","cl","gg"]', () => run(['lc', 'cl', 'gg']));
A.scenario('Pairs only', '6 words', () => run(['ab', 'ty', 'yt', 'lc', 'cl', 'ab']));
""",
        ),
    ],
)
