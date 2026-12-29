"""953. Verifying an Alien Dictionary"""

PROBLEM = dict(
    num=953,
    slug='verifying-an-alien-dictionary',
    title='Verifying an Alien Dictionary',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return whether `words` are sorted according to the alphabet `order`. A word that is the beginning of another one comes first.

**Example**
```
["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz"   → true
["word","world","row"], "worldabcefghijkmnpqstuvxyz" → false
["apple","app"], normal alphabet                     → false
```

**Constraints**
* up to `100` words with up to `20` letters
""",
    test=r"""
static AlienDictionary solution;

TEST(examples) {
    expectTrue(solution.isAlienSorted({"hello", "leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
    expectFalse(solution.isAlienSorted({"word", "world", "row"}, "worldabcefghijkmnpqstuvxyz"));
    expectFalse(solution.isAlienSorted({"apple", "app"}, "abcdefghijklmnopqrstuvwxyz"));
    expectTrue(solution.isAlienSorted({"app", "apple"}, "abcdefghijklmnopqrstuvwxyz"));
}
""",
    versions=[
        dict(
            name='Translate and compare',
            idea='Replace each letter by the normal letter of the same rank; then ordinary string comparison works.',
            approach=r"""
**Reuse the normal order.** After the translation, the operator `>` of `std::string` gives the alien order, including the rule for beginnings.

* Time: **O(n)** — translating and comparing all letters.
* Space: **O(n)** — the translated words.
""",
            code=r"""
class AlienDictionary {
public:
    bool isAlienSorted(const std::vector<std::string>& words, const std::string& order) {
        std::string last;
        for (const std::string& word : words) {
            std::string now;
            for (char c : word) now += static_cast<char>('a' + order.find(c));
            if (last > now) return false;
            last = std::move(now);
        }
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W, o) {
  const T = []; A.step('Translate each letter to the normal letter of the same rank.', A.chars('order', o), A.chars('normal', 'abcdefghijklmnopqrstuvwxyz')); for (const w of W) { T.push([...w].map(c => String.fromCharCode(97 + o.indexOf(c))).join('')); const k = T.length - 1, bad = k && T[k - 1] > T[k]; A.step(`"${w}" becomes "${T[k]}"${k ? `: ${bad ? 'smaller than' : 'not smaller than'} the word before` : ''}.`, A.arr('words', W, { noIdx: true, hl: { [k]: 'cur' } }), A.arr('translated', T, { noIdx: true, hl: { [k]: bad ? 'bad' : 'ok' } })); if (bad) { A.step('Not sorted.', A.text('Result', false, 'bad')); return; } } A.step('Sorted.', A.text('Result', true, 'ok'));
}
A.scenario('Wrong letter order', '"word", "world", "row"', () => run(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz'));
""",
        ),
        dict(
            name='Compare neighbours by rank',
            idea='Store the place of each letter in the alien alphabet and compare each word with the next.',
            approach=r"""
**First difference decides.** `rank[c]` is the position of letter `c`. For two neighbouring words, find the first index where they differ and compare the ranks. If there is none, the first word must not be longer. Neighbours are enough because the order is transitive.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 ranks.
""",
            code=r"""
class AlienDictionary {
public:
    bool isAlienSorted(const std::vector<std::string>& words, const std::string& order) {
        std::vector<int> rank(26);
        for (int i = 0; i < 26; ++i) rank[order[i] - 'a'] = i;
        for (int w = 1; w < std::ssize(words); ++w) {
            const std::string& a = words[w - 1];
            const std::string& b = words[w];
            int i = 0;
            while (i < std::ssize(a) && i < std::ssize(b) && a[i] == b[i]) ++i;
            if (i == std::ssize(a)) continue;
            if (i == std::ssize(b) || rank[a[i] - 'a'] > rank[b[i] - 'a']) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(W, o) {
  A.step('The alien alphabet gives each letter a rank.', A.chars('order', o), A.arr('words', W, { noIdx: true })); for (let w = 1; w < W.length; w++) { const a = W[w - 1], b = W[w]; let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++; A.step(`Compare "${a}" and "${b}": ${i ? `the first ${i} letter${i > 1 ? 's are' : ' is'} equal` : 'they differ at once'}.`, A.chars('first', a, { hl: i < a.length ? { [i]: 'cur' } : {} }), A.chars('second', b, { hl: i < b.length ? { [i]: 'cur' } : {} })); if (i === a.length) { A.step(`"${a}" is the beginning of "${b}": right order.`, A.arr('words', W, { noIdx: true, hl: { [w - 1]: 'ok', [w]: 'ok' } })); continue; } const bad = i === b.length || o.indexOf(a[i]) > o.indexOf(b[i]); A.step(i === b.length ? `"${b}" is shorter and must come first.` : `${a[i]} has rank ${o.indexOf(a[i])}, ${b[i]} has rank ${o.indexOf(b[i])}: ${bad ? 'wrong order' : 'right order'}.`, A.chars('order', o, { hl: i === b.length ? {} : { [o.indexOf(a[i])]: bad ? 'bad' : 'ok', [o.indexOf(b[i])]: bad ? 'bad' : 'ok' } })); if (bad) { A.step('Not sorted.', A.text('Result', false, 'bad')); return; } } A.step('All neighbours are in order.', A.text('Result', true, 'ok'));
}
A.scenario('Sorted words', '"hello", "leetcode"', () => run(['hello', 'leetcode'], 'hlabcdefgijkmnopqrstuvwxyz'));
A.scenario('Wrong letter order', '"word", "world", "row"', () => run(['word', 'world', 'row'], 'worldabcefghijkmnpqstuvxyz'));
""",
        ),
    ],
)
