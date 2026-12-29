"""1002. Find Common Characters"""

PROBLEM = dict(
    num=1002,
    slug='find-common-characters',
    title='Find Common Characters',
    diff='Easy',
    topic='Counting',
    spec=r"""
Return all letters that occur in every word, including repetitions, in any order.

**Example**
```
["bella","label","roller"] → ["e","l","l"]
["cool","lock","cook"]     → ["c","o"]
```

**Constraints**
* up to `100` words with up to `100` lowercase letters
""",
    test=r"""
static CommonCharacters solution;

static void check(const std::vector<std::string>& words, const std::vector<std::string>& expected) {
    std::vector<std::string> out = solution.commonChars(words);
    std::sort(out.begin(), out.end());
    expectEqual(expected, out);
}

TEST(examples) {
    check(std::vector<std::string>{"bella", "label", "roller"}, {"e", "l", "l"});
    check(std::vector<std::string>{"cool", "lock", "cook"}, {"c", "o"});
    check(std::vector<std::string>{"a", "b"}, {});
    check(std::vector<std::string>{"aab"}, {"a", "a", "b"});
}
""",
    versions=[
        dict(
            name='Cross out letters',
            idea='Take each letter of the first word and cross it out in all others.',
            approach=r"""
**Like on paper.** A letter of the first word is common if it can still be found in every other word; the found copies are removed, so that repetitions are counted correctly.

* Time: **O(m · L)** — for each of the `m` letters of the first word, a search in all words.
* Space: **O(L)** — the changeable copies.
""",
            code=r"""
class CommonCharacters {
public:
    std::vector<std::string> commonChars(const std::vector<std::string>& words) {
        std::vector<std::string> rest(words.size());
        for (int i = 0; i < std::ssize(words); ++i) rest[i] = words[i];
        std::vector<std::string> out;
        for (char c : words[0]) {
            std::string letter = std::string(1, c);
            bool everywhere = true;
            for (std::string& r : rest) {
                int at = static_cast<int>(r.find(letter));
                if (at < 0) everywhere = false;
                else r.erase(at, 1);
            }
            if (everywhere) out.push_back(letter);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(W) {
  const R = W.map(w => [...w]), o = []; A.step('Take the letters of the first word one by one.', R.map((r, i) => A.chars(`word ${i + 1}`, r))); for (const c of W[0]) { const f = R.map(r => r.indexOf(c)), all = f.every(x => x >= 0); if (all) o.push(c); A.step(all ? `${c} is in every word: cross it out everywhere.` : `${c} is missing in "${W[f.findIndex(x => x < 0)]}"${f.filter(x => x < 0).length > 1 ? ' and others' : ''}.`, R.map((r, i) => A.chars(`word ${i + 1}`, r, { hl: { [f[i]]: all ? 'ok' : 'bad' } })), A.arr('common', o, { noIdx: true })); R.forEach((r, i) => { if (f[i] >= 0) r[f[i]] = '·'; }); } A.step(`${o.length} common letters.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Repeated letter', 'bella, label, roller', () => run(['bella', 'label', 'roller']));
""",
        ),
        dict(
            name='Minimum of the letter counts',
            idea='A letter is common as often as it occurs in the word where it is rarest.',
            approach=r"""
**26 counters.** Count the letters of each word and keep the smallest count per letter over all words.

* Time: **O(L)** — `L` is the total number of letters, plus 26 per word.
* Space: **O(1)** — two arrays of 26 counters.
""",
            code=r"""
class CommonCharacters {
public:
    std::vector<std::string> commonChars(const std::vector<std::string>& words) {
        std::vector<int> common(26, INT_MAX);
        for (const std::string& w : words) {
            std::vector<int> count(26);
            for (char c : w) ++count[c - 'a'];
            for (int i = 0; i < 26; ++i) common[i] = std::min(common[i], count[i]);
        }
        std::vector<std::string> out;
        for (int i = 0; i < 26; ++i)
            for (int k = 0; k < common[i]; ++k) out.push_back(std::string(1, static_cast<char>('a' + i)));
        return out;
    }
};
""",
            trace=r"""
function run(W) {
  const C = w => { const c = {}; [...w].sort().forEach(x => (c[x] = (c[x] || 0) + 1)); return c; }; let m = C(W[0]); A.step(`Letters of "${W[0]}".`, A.map('common', m)); for (const w of W.slice(1)) { const c = C(w); A.step(`Count the letters of "${w}".`, A.map('this word', c), A.map('common', m)); m = Object.fromEntries(Object.entries(m).map(([k, v]) => [k, Math.min(v, c[k] || 0)]).filter(e => e[1])); A.step('Keep the smaller count of each letter.', A.map('common', m)); } const o = Object.entries(m).flatMap(([k, v]) => new Array(v).fill(k)); A.step(`${o.length} common letters.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Repeated letter', 'bella, label, roller', () => run(['bella', 'label', 'roller']));
A.scenario('Two common letters', 'cool, lock, cook', () => run(['cool', 'lock', 'cook']));
""",
        ),
    ],
)
