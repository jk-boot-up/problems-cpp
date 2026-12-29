"""187. Repeated DNA Sequences"""

PROBLEM = dict(
    num=187,
    slug='repeated-dna-sequences',
    title='Repeated DNA Sequences',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
A DNA string uses the letters `A`, `C`, `G`, `T`. Return every 10-letter substring that occurs **more than once**, each reported once.

**Example**
```
"AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT" → ["AAAAACCCCC","CCCCCAAAAA"]
"AAAAAAAAAAAAA"                    → ["AAAAAAAAAA"]
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static RepeatedDNA solution;

TEST(examples) {
    expectEqual({"AAAAACCCCC", "CCCCCAAAAA"}, solution.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"));
    expectEqual({"AAAAAAAAAA"}, solution.findRepeatedDnaSequences("AAAAAAAAAAAAA"));
    expectEqual({}, solution.findRepeatedDnaSequences("ACGT"));
    expectEqual({}, solution.findRepeatedDnaSequences("ACGTACGTAC"));
}
""",
    versions=[
        dict(
            name='Set of substrings',
            idea='Slice every 10-letter window and remember it in a set of strings.',
            approach=r"""
**Substring set.** For each start, take the 10-letter substring. Adding it to `seen` fails for a repeat; report it the first time that
happens.

* Time: **O(n · L)** — `L = 10` characters copied and hashed per window.
* Space: **O(n · L)** — the stored substrings.
""",
            code=r"""
class RepeatedDNA {
public:
    std::vector<std::string> findRepeatedDnaSequences(const std::string& s) {
        MyHashSet<std::string> seen;
        MyHashSet<std::string> reported;
        std::vector<std::string> out;
        for (int i = 0; i + 10 <= std::ssize(s); ++i) {
            std::string w = s.substr(i, 10);
            if (!seen.insert(w) && reported.insert(w)) out.push_back(w);
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const seen = new Set(), rep = new Set(), out = [];
  A.step('Slide a 10-letter window and keep every window in a set.', A.chars('dna', s));
  for (let i = 0; i + 10 <= s.length; i++) {
    const w = s.slice(i, i + 10), range = [i, i + 9];
    if (!seen.has(w)) { seen.add(w); A.step(`"${w}" is new.`, A.chars('dna', s, { range }), A.vars({ 'distinct windows': seen.size })); }
    else if (!rep.has(w)) { rep.add(w); out.push(w); A.step(`"${w}" is already in the set: report it.`, A.chars('dna', s, { range }), A.arr('repeated', out, { hl: { [out.length - 1]: 'ok' } })); }
    else A.step(`"${w}" was reported already.`, A.chars('dna', s, { range }), A.arr('repeated', out));
  }
  A.step(`Done: ${out.length} repeated sequence${out.length === 1 ? '' : 's'}.`, A.arr('repeated', out));
}
A.scenario('All A', '"AAAAAAAAAAAAA"', () => run('AAAAAAAAAAAAA'));
""",
        ),
        dict(
            name='Rolling 2-bit encoding',
            idea='Encode each 10-letter window as a 20-bit integer and roll it forward one letter at a time.',
            approach=r"""
**Two bits per letter.** Map `A,C,G,T` to `0..3`. A window of 10 letters fits in 20 bits. Sliding right, shift the code left by 2, add the
new letter, and mask to 20 bits, all in O(1). Keep a set of codes seen once and a set of codes already reported.

* Time: **O(n)** — constant work per position.
* Space: **O(n)** — the two integer sets.
""",
            code=r"""
class RepeatedDNA {
public:
    std::vector<std::string> findRepeatedDnaSequences(const std::string& s) {
        std::vector<int> code(128);
        code['C'] = 1;
        code['G'] = 2;
        code['T'] = 3;
        int mask = (1 << 20) - 1, h = 0;
        MyHashSet<int> seen;
        MyHashSet<int> reported;
        std::vector<std::string> out;
        for (int i = 0; i < std::ssize(s); ++i) {
            h = ((h << 2) | code[s[i]]) & mask;
            if (i >= 9 && !seen.insert(h) && reported.insert(h)) out.push_back(s.substr(i - 9, 10));
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const code = { A: 0, C: 1, G: 2, T: 3 }, mask = (1 << 20) - 1, seen = new Set(), rep = new Set(), out = [];
  A.step('Each letter becomes 2 bits (A=00, C=01, G=10, T=11). A 10-letter window is a 20-bit number.', A.chars('dna', s), A.vars(code, 'Codes'));
  let h = 0;
  for (let i = 0; i < s.length; i++) {
    h = ((h << 2) | code[s[i]]) & mask;
    if (i < 9) continue;
    const w = s.slice(i - 9, i + 1), range = [i - 9, i];
    if (!seen.has(h)) { seen.add(h); A.step(`Window "${w}" → code ${h}. First time: remember it.`, A.chars('dna', s, { range }), A.vars({ code: h, seen: seen.size })); }
    else if (!rep.has(h)) { rep.add(h); out.push(w); A.step(`Window "${w}" → code ${h} was seen before. Report it.`, A.chars('dna', s, { range, hl: Object.fromEntries(Array.from({ length: 10 }, (_, k) => [i - 9 + k, 'ok'])) }), A.arr('repeated', out, { hl: { [out.length - 1]: 'ok' } })); }
    else A.step(`Window "${w}" was already reported; skip it.`, A.chars('dna', s, { range }), A.arr('repeated', out));
  }
  A.step(`Done: ${out.length} repeated sequence${out.length === 1 ? '' : 's'}.`, A.arr('repeated', out, { hl: Object.fromEntries(out.map((_, i) => [i, 'ok'])) }));
}
A.scenario('All A', '"AAAAAAAAAAAAA"', () => run('AAAAAAAAAAAAA'));
A.scenario('Two repeats', '"AAAAACCCCCAAAAACCCCCC"', () => run('AAAAACCCCCAAAAACCCCCC'));
""",
        ),
    ],
)
