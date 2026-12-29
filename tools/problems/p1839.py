"""1839. Longest Substring Of All Vowels in Order"""

PROBLEM = dict(
    num=1839,
    slug='longest-substring-of-all-vowels-in-order',
    title='Longest Substring Of All Vowels in Order',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
A string is beautiful if it contains all vowels `a e i o u` and they are in alphabetical order. Return the length of the longest beautiful substring of `word` (only vowels), or 0.

**Example**
```
"aeiaaioaaaaeiiiiouuuooaauuaeiu" → 13
"aeeeiiiioooauuuaeiou"           → 5
"a"                              → 0
```

**Constraints**
* `1 <= word.length <= 5 * 10^5`
""",
    test=r"""
static LongestVowelsInOrder solution;

TEST(examples) {
    expectEqual(13, solution.longestBeautifulSubstring("aeiaaioaaaaeiiiiouuuooaauuaeiu"));
    expectEqual(5, solution.longestBeautifulSubstring("aeeeiiiioooauuuaeiou"));
    expectEqual(0, solution.longestBeautifulSubstring("a"));
    expectEqual(0, solution.longestBeautifulSubstring("eiou"));
}
""",
    versions=[
        dict(
            name='Expect the vowels one after another',
            idea='From each a, read as many of every vowel as possible in the fixed order.',
            approach=r"""
**Five loops.** At an `a`, skip all `a`, then all `e`, and so on. If every vowel occurred at least once, the length counts. Continue where the reading stopped, since nothing before it can start a longer one.

* Time: **O(n)** — the reader never goes back.
* Space: **O(1)**
""",
            code=r"""
class LongestVowelsInOrder {
public:
    int longestBeautifulSubstring(const std::string& word) {
        int best = 0, n = std::ssize(word);
        for (int i = 0; i < n;) {
            if (word[i] != 'a') {
                ++i;
                continue;
            }
            int start = i, kinds = 0;
            for (char v : std::string("aeiou")) {
                if (i == n || word[i] != v) break;
                ++kinds;
                while (i < n && word[i] == v) ++i;
            }
            if (kinds == 5) best = std::max(best, i - start);
        }
        return best;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(w) {
  let b = 0, i = 0; A.step('Look for an a, then read e, i, o, u in this order.', A.chars('word', w)); while (i < w.length) { if (w[i] !== 'a') { A.step(`${w[i]} cannot be the start.`, A.chars('word', w, { hl: { [i]: 'bad' } })); i++; continue; } const s = i; let k = 0, m = ''; for (const v of 'aeiou') { if (w[i] !== v) { m = v; break; } k++; while (w[i] === v) i++; } if (k === 5) b = Math.max(b, i - s); A.step(k === 5 ? `From ${s} to ${i - 1}: all vowels, length ${i - s}.` : `From ${s} to ${i - 1}: then ${m} is missing.`, A.chars('word', w, { range: [s, i - 1], hl: Object.fromEntries([...Array(i - s).keys()].map(q => [s + q, k === 5 ? 'ok' : 'cur'])) }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two candidates', '"aeiouuaaeiiou"', () => run('aeiouuaaeiiou'));
A.scenario('Wrong start', '"eiouaeioau"', () => run('eiouaeioau'));
""",
        ),
        dict(
            name='Count length and kinds',
            idea='In a run that never falls, five different vowels mean that all are there in order.',
            approach=r"""
**Compare with the previous letter.** While the letters do not fall, the run goes on; a larger letter is a new kind. A smaller letter starts a new run. With five kinds the run must begin with `a` and contain everything.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class LongestVowelsInOrder {
public:
    int longestBeautifulSubstring(const std::string& word) {
        int best = 0, length = 1, kinds = 1;
        for (int i = 1; i < std::ssize(word); ++i) {
            char last = word[i - 1], c = word[i];
            if (c < last) length = kinds = 0;
            ++length;
            if (c != last) ++kinds;
            if (kinds == 5) best = std::max(best, length);
        }
        return best;
    }
};
""",
            trace=r"""
function run(w) {
  let b = 0, l = 1, k = 1; A.step('Start with the first letter.', A.chars('word', w, { hl: { 0: 'cur' } }), A.vars({ length: 1, kinds: 1 })); for (let i = 1; i < w.length; i++) { const r = w[i] < w[i - 1]; if (r) l = k = 0; l++; if (w[i] !== w[i - 1]) k++; if (k === 5) b = Math.max(b, l); A.step(r ? `${w[i]} comes before ${w[i - 1]}: start again.` : w[i] === w[i - 1] ? `Another ${w[i]}.` : `${w[i]} is a new kind.${k === 5 ? ' All five are there!' : ''}`, A.chars('word', w, { range: [i - l + 1, i], hl: { [i]: r ? 'bad' : k === 5 ? 'ok' : 'cur' } }), A.vars({ length: l, kinds: k, best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two candidates', '"aeiouuaaeiiou"', () => run('aeiouuaaeiiou'));
A.scenario('Never complete', '"aeioaeiu"', () => run('aeioaeiu'));
""",
        ),
    ],
)
