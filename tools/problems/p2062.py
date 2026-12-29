"""2062. Count Vowel Substrings of a String"""

PROBLEM = dict(
    num=2062,
    slug='count-vowel-substrings-of-a-string',
    title='Count Vowel Substrings of a String',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Count the substrings of `word` that consist only of vowels and contain all five vowels.

**Example**
```
"aeiouu"        → 2
"unicornarihan" → 0
"cuaieuouac"    → 7
```

**Constraints**
* `1 <= word.length <= 100`
""",
    test=r"""
static CountVowelSubstrings solution;

TEST(examples) {
    expectEqual(2, solution.countVowelSubstrings("aeiouu"));
    expectEqual(0, solution.countVowelSubstrings("unicornarihan"));
    expectEqual(7, solution.countVowelSubstrings("cuaieuouac"));
    expectEqual(0, solution.countVowelSubstrings("aeio"));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='From each start, move right while the letters are vowels and count once all five are present.',
            approach=r"""
**Brute force.** A five-bit mask records the vowels seen since the start. Every end with a full mask counts.

* Time: **O(n²)** — every start and end.
* Space: **O(1)** — the mask.
""",
            code=r"""
class CountVowelSubstrings {
public:
    int countVowelSubstrings(const std::string& word) {
        int total = 0;
        for (int i = 0; i < std::ssize(word); ++i) {
            int mask = 0;
            for (int j = i; j < std::ssize(word); ++j) {
                int v = static_cast<int>(std::string("aeiou").find(word[j]));
                if (v < 0) break;
                mask |= 1 << v;
                if (mask == 31) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(w) {
  let t = 0; A.step('Extend every start while there are only vowels.', A.chars('word', w));
  for (let i = 0; i < w.length; i++) { const s = new Set(); let j = i, n = 0; for (; j < w.length && 'aeiou'.includes(w[j]); j++) { s.add(w[j]); if (s.size === 5) n++; } t += n; A.step(j === i ? `'${w[i]}' is not a vowel.` : `From ${i}: vowels ${[...s].join(', ')}; ${n} complete substring${n === 1 ? '' : 's'}.`, A.chars('word', w, j > i ? { range: [i, j - 1], hl: { [i]: n ? 'ok' : 'cur' } } : { hl: { [i]: 'bad' } }), A.vars({ total: t })); }
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Consonants at the ends', '"cuaieuouac"', () => run('cuaieuouac'));
""",
        ),
        dict(
            name='Last position of each vowel',
            idea='A vowel stretch ending here is complete for every start up to the oldest of the five last positions.',
            approach=r"""
**The oldest last position.** Remember where the current run of vowels began and the last index of each vowel. For the end `i`, a start `s` works if it is inside the run and not after the smallest of the five last positions. That gives
`oldest - runStart + 1` substrings, if positive.

* Time: **O(n)** — five lookups per character.
* Space: **O(1)** — five positions.
""",
            code=r"""
class CountVowelSubstrings {
public:
    int countVowelSubstrings(const std::string& word) {
        std::vector<int> last(5, -1);
        int runStart = 0, total = 0;
        for (int i = 0; i < std::ssize(word); ++i) {
            int v = static_cast<int>(std::string("aeiou").find(word[i]));
            if (v < 0) {
                runStart = i + 1;
                continue;
            }
            last[v] = i;
            int oldest = i;
            for (int p : last) oldest = std::min(oldest, p);
            total += std::max(0, oldest - runStart + 1);
        }
        return total;
    }
};
""",
            trace=r"""
function run(w) {
  const L = { a: -1, e: -1, i: -1, o: -1, u: -1 }; let s = 0, t = 0; A.step('Track the last index of every vowel.', A.chars('word', w), A.map('last', L));
  [...w].forEach((c, i) => { if (!(c in L)) { s = i + 1; A.step(`'${c}' is a consonant: a new run can start at ${i + 1}.`, A.chars('word', w, { hl: { [i]: 'bad' } }), A.map('last', L), A.vars({ 'run start': s, total: t })); return; } L[c] = i; const o = Math.min(...Object.values(L)), n = Math.max(0, o - s + 1); t += n; A.step(n ? `'${c}': the oldest last position is ${o}, so ${n} start${n > 1 ? 's' : ''} from ${s} to ${o} work.` : `'${c}': not all five vowels are in this run yet.`, A.chars('word', w, { range: [s, i], hl: { [i]: n ? 'ok' : 'cur' } }), A.map('last', L), A.vars({ 'run start': s, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One extra u', '"aeiouu"', () => run('aeiouu'));
A.scenario('Consonants at the ends', '"cuaieuouac"', () => run('cuaieuouac'));
""",
        ),
    ],
)
