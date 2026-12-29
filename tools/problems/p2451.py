"""2451. Odd String Difference"""

PROBLEM = dict(
    num=2451,
    slug='odd-string-difference',
    title='Odd String Difference',
    diff='Easy',
    topic='Strings',
    spec=r"""
All words have equal length. The differences between neighbouring letters are the same for all words except one. Return this word.

**Example**
```
["adc","wzy","abc"]       → "abc"
["aaa","bob","ccc","ddd"] → "bob"
```

**Constraints**
* `3 <= words.length <= 100`, words of `2` to `20` letters
""",
    test=r"""
static OddString solution;

TEST(examples) {
    expectEqual("abc", solution.oddString({"adc", "wzy", "abc"}));
    expectEqual("bob", solution.oddString({"aaa", "bob", "ccc", "ddd"}));
    expectEqual("ba", solution.oddString({"ba", "ab", "cd"}));
}
""",
    versions=[
        dict(
            name='Group by differences',
            idea='Write the differences as a text key and look for the key that occurs once.',
            approach=r"""
**Hash map.** The map stores the last index and the count for each key. The key with count 1 belongs to the answer.

* Time: **O(n · m)** — one key per word.
* Space: **O(m)** — only two different keys, of length `m`.
""",
            code=r"""
class OddString {
    struct Group {
        int count = 0;
        int lastIndex = 0;
    };

public:
    std::string oddString(const std::vector<std::string>& words) {
        MyHashMap<std::string, Group> groups;  // differences -> the words that have them
        for (int i = 0; i < std::ssize(words); ++i) {
            std::string key;
            for (int j = 1; j < std::ssize(words[i]); ++j) key += std::to_string(words[i][j] - words[i][j - 1]) + ",";
            Group& group = groups[key];
            ++group.count;
            group.lastIndex = i;
        }
        for (const auto& e : groups) {
            if (e.value.count == 1) return words[e.value.lastIndex];
        }
        throw std::invalid_argument("no odd word");
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W) {
  const D = w => [...w].slice(1).map((c, i) => c.charCodeAt(0) - w.charCodeAt(i)).join(', '), M = {}; A.step('Group the words by their differences.', A.arr('words', W)); W.forEach((w, i) => { (M[D(w)] ??= []).push(w); A.step(`${w} has the differences ${D(w)}.`, A.arr('words', W, { hl: { [i]: 'cur' } }), A.map('groups', Object.fromEntries(Object.entries(M).map(([k, v]) => [k, v.join(' ')])), { hl: D(w) })); }); const [k, v] = Object.entries(M).find(e => e[1].length === 1); A.step(`Only ${v[0]} is alone.`, A.map('groups', Object.fromEntries(Object.entries(M).map(([a, b]) => [a, b.join(' ')])), { hl: k }), A.text('Result', v[0], 'ok'));
}
A.scenario('Second word is odd', '4 words', () => run(['aaa', 'bob', 'ccc', 'ddd']));
""",
        ),
        dict(
            name='The first three decide',
            idea='Among three words, at least two share the common pattern.',
            approach=r"""
**Compare with the first word.** Two words have the same differences if the distance between their letters is the same at every index. If the first two agree, the odd one comes later: find it. If not, one of these two is odd, and the third word tells which.

* Time: **O(n · m)** — each word is compared once; `m` is the word length.
* Space: **O(1)**
""",
            code=r"""
class OddString {
public:
    std::string oddString(const std::vector<std::string>& words) {
        if (!same(words[0], words[1])) return same(words[0], words[2]) ? words[1] : words[0];
        int i = 2;
        while (same(words[0], words[i])) ++i;
        return words[i];
    }

private:
    bool same(const std::string& a, const std::string& b) {
        int shift = a[0] - b[0];
        for (int i = 1; i < std::ssize(a); ++i)
            if (a[i] - b[i] != shift) return false;
        return true;
    }
};
""",
            trace=r"""
function run(W) {
  const D = w => [...w].slice(1).map((c, i) => c.charCodeAt(0) - w.charCodeAt(i)).join(' '), s = (i, j) => D(W[i]) === D(W[j]), V = h => A.arr('words', W, { hl: h }); A.step('Compare the differences of the first two words.', V({ 0: 'cur', 1: 'cur' })); const E = s(0, 1); A.step(`${W[0]}: ${D(W[0])}. ${W[1]}: ${D(W[1])}. ${E ? 'Equal' : 'Different'}.`, V({ 0: E ? 'ok' : 'bad', 1: E ? 'ok' : 'bad' })); let r; if (!E) { const q = s(0, 2); r = q ? 1 : 0; A.step(`The third word decides. ${W[2]}: ${D(W[2])}, like ${W[1 - r]}.`, V({ 2: 'cur', [1 - r]: 'ok', [r]: 'bad' })); } else for (r = 2; ; r++) { const q = s(0, r); A.step(`${W[r]}: ${D(W[r])}, ${q ? 'equal' : 'different'}.`, V({ 0: 'ok', [r]: q ? 'ok' : 'bad' })); if (!q) break; } A.step(`The odd word is at index ${r}.`, V({ [r]: 'bad' })); A.step(`${W[r]}.`, A.text('Result', W[r], 'ok'));
}
A.scenario('Second word is odd', '4 words', () => run(['aaa', 'bob', 'ccc', 'ddd']));
A.scenario('Later word is odd', '5 words', () => run(['adc', 'wzy', 'bed', 'cfe', 'abc']));
""",
        ),
    ],
)
