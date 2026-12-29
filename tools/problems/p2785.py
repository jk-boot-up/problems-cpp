"""2785. Sort Vowels in a String"""

PROBLEM = dict(
    num=2785,
    slug='sort-vowels-in-a-string',
    title='Sort Vowels in a String',
    diff='Medium',
    topic='Strings',
    spec=r"""
Consonants keep their places. The vowels (`a e i o u`, in lower and upper case) are rearranged by ascending ASCII value; capitals come first. Return the new string.

**Example**
```
"lEetcOde" → "lEOtcede"
"lYmpH"    → "lYmpH"
```

**Constraints**
* `1 <= s.length <= 10^5`, only letters
""",
    test=r"""
static SortVowels solution;

TEST(examples) {
    expectEqual("lEOtcede", solution.sortVowels("lEetcOde"));
    expectEqual("lYmpH", solution.sortVowels("lYmpH"));
    expectEqual("Aaeu", solution.sortVowels("uaeA"));
}
""",
    versions=[
        dict(
            name='Sort the vowels',
            idea='Take out all vowels, sort them, and put them back.',
            approach=r"""
**Library sort.** Sorting characters uses their ASCII values, so capitals come first automatically.

* Time: **O(n log n)** — sorting the vowels.
* Space: **O(n)** — vowels and the new string.
""",
            code=r"""
class SortVowels {
public:
    std::string sortVowels(const std::string& s) {
        std::string out = s;
        std::string vowels(out.size(), '\0');
        int size = 0, next = 0;
        for (char c : out)
            if (isVowel(c)) vowels[size++] = c;
        std::sort(vowels.begin(), vowels.begin() + size);
        for (int i = 0; i < std::ssize(out); ++i)
            if (isVowel(out[i])) out[i] = vowels[next++];
        return out;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s) {
  const I = [...s].flatMap((c, i) => ('aeiouAEIOU'.includes(c) ? [i] : [])), v = I.map(i => s[i]), o = [...s]; A.step('Take out the vowels.', A.chars('s', s, { hl: Object.fromEntries(I.map(i => [i, 'alt'])) }), A.arr('vowels', v)); v.sort(); A.step('Sort them.', A.arr('vowels', v)); I.forEach((i, k) => { o[i] = v[k]; A.step(`Write ${v[k]} to index ${i}.`, A.chars('out', o, { hl: { [i]: 'ok' } }), A.arr('vowels', v, { hl: { [k]: 'cur' } })); }); A.step(`${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Capitals first', '"lEetcOde"', () => run('lEetcOde'));
""",
        ),
        dict(
            name='Counting sort',
            idea='There are only ten different vowels; count them and write them back in order.',
            approach=r"""
**Ten counters.** Count each vowel. Go through the string again: whenever a vowel stands there, write the smallest one that is left.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the new string.
""",
            code=r"""
class SortVowels {
public:
    std::string sortVowels(const std::string& s) {
        std::string vowels = "AEIOUaeiou";
        std::vector<int> count(10);
        for (char c : s)
            if (static_cast<int>(vowels.find(c)) >= 0) ++count[static_cast<int>(vowels.find(c))];
        std::string out = s;
        int next = 0;
        for (int i = 0; i < std::ssize(out); ++i) {
            if (static_cast<int>(vowels.find(out[i])) < 0) continue;
            while (count[next] == 0) ++next;
            out[i] = vowels[next];
            --count[next];
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const V = [...'AEIOUaeiou'], C = V.map(v => [...s].filter(c => c === v).length), o = [...s]; const M = h => A.map('left', Object.fromEntries(V.map((v, i) => [v, C[i]]).filter(e => e[1])), { hl: h }); A.step('Count the vowels.', A.chars('s', s, { hl: Object.fromEntries([...s].flatMap((c, i) => (V.includes(c) ? [[i, 'alt']] : []))) }), M()); let n = 0; o.forEach((c, i) => { if (!V.includes(c)) { A.step(`${c} is a consonant and stays.`, A.chars('out', o, { hl: { [i]: 'sel' } }), M()); return; } while (!C[n]) n++; o[i] = V[n]; C[n]--; A.step(`Place of a vowel: write ${V[n]}.`, A.chars('out', o, { hl: { [i]: 'ok' } }), M(V[n])); }); A.step(`${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Capitals first', '"lEetcOde"', () => run('lEetcOde'));
A.scenario('No vowels', '"lYmpH"', () => run('lYmpH'));
""",
        ),
    ],
)
