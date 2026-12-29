"""1189. Maximum Number of Balloons"""

PROBLEM = dict(
    num=1189,
    slug='maximum-number-of-balloons',
    title='Maximum Number of Balloons',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Using each character of `text` at most once, how many times can you form the word `"balloon"`?

**Example**
```
"nlaebolko" → 1,   "loonbalxballpoon" → 2,   "leetcode" → 0
```

**Constraints**
* `1 <= text.length <= 10^4`
""",
    test=r"""
static MaximumBalloons solution;

static void counts(const std::string& text, int expected) { expectEqual(expected, solution.maxNumberOfBalloons(text)); }

TEST(countsTable) {
    counts("nlaebolko", 1);
    counts("loonbalxballpoon", 2);
    counts("leetcode", 0);
}
""",
    versions=[
        dict(
            name='Take out one word after the other',
            idea='Remove the letters of "balloon" from the text until one is missing.',
            approach=r"""
**Simulation.** `indexOf` searches each letter. If one is not found, the last word cannot be completed.

* Time: **O(n²)** — up to `n` removals with a search and a shift; the counters of the next version avoid this.
* Space: **O(n)** — the changeable text.
""",
            code=r"""
class MaximumBalloons {
public:
    int maxNumberOfBalloons(const std::string& text) {
        std::string letters = text;
        for (int words = 0;; ++words) {
            for (char c : std::string("balloon")) {
                int i = static_cast<int>(letters.find(std::string(1, c)));
                if (i < 0) return words;
                letters.erase(i, 1);
            }
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let L = [...s], w = 0; A.step('Take out the letters of balloon.', A.chars('letters', L)); for (;;) { const U = new Set(); let m = null; for (const c of 'balloon') { const i = L.findIndex((x, k) => x === c && !U.has(k)); if (i < 0) { m = c; break; } U.add(i); } const H = Object.fromEntries([...U].map(i => [i, m ? 'sel' : 'ok'])); if (m) { A.step(`The letter ${m} is missing for another word.`, A.chars('letters', L.length ? L : ' ', { hl: H }), A.vars({ words: w })); break; } w++; A.step('A complete word is found.', A.chars('letters', L, { hl: H }), A.vars({ words: w })); L = L.filter((_, i) => !U.has(i)); A.step(`${L.length} letter${L.length === 1 ? ' is' : 's are'} left.`, A.chars('letters', L.length ? L : ' '), A.vars({ words: w })); } A.step(`${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two balloons', '"loonbalxballpoon"', () => run('loonbalxballpoon'));
A.scenario('One balloon', '"nlaebolko"', () => run('nlaebolko'));
""",
        ),
        dict(
            name='Letter counts',
            idea="Count letters; the answer is limited by the scarcest letter of 'balloon' (l and o are needed twice).",
            approach=r"""
**Bottleneck.** Count letters; the answer is `min(b, a, l/2, o/2, n)`.

* Time: **O(n)** — one counting pass.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class MaximumBalloons {
public:
    int maxNumberOfBalloons(const std::string& text) {
        std::vector<int> c(26);
        for (char ch : text) ++c[ch - 'a'];
        return std::min(std::min(c['b' - 'a'], c['a' - 'a']),
                        std::min(std::min(c['l' - 'a'] / 2, c['o' - 'a'] / 2), c['n' - 'a']));
    }
};
""",
            trace=r"""
function run(text) {
  const c = {}; for (const ch of text) c[ch] = (c[ch] || 0) + 1;
  const need = { b: 1, a: 1, l: 2, o: 2, n: 1 }, per = Object.fromEntries(Object.keys(need).map(k => [k, Math.floor((c[k] || 0) / need[k])]));
  A.step('"balloon" needs b, a, n once and l, o twice.', A.chars('text', text), A.map('letter counts', Object.fromEntries(Object.keys(need).map(k => [k, c[k] || 0]))));
  const ans = Math.min(...Object.values(per)), worst = Object.keys(per).find(k => per[k] === ans);
  A.step(`Balloons each letter allows: ${Object.entries(per).map(([k, v]) => `${k}: ${v}`).join(', ')}. '${worst}' is the bottleneck: ${ans}.`, A.map('balloons per letter', per), A.text('Result', ans, 'ok'));
}
A.scenario('Two balloons', 'text = "loonbalxballpoon"', () => run('loonbalxballpoon'));
""",
        ),
    ],
)
