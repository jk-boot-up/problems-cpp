"""3019. Number of Changing Keys"""

PROBLEM = dict(
    num=3019,
    slug='number-of-changing-keys',
    title='Number of Changing Keys',
    diff='Easy',
    topic='String',
    spec=r"""
A user typed the letters of `s`. Return how often the key changed; upper and lower case of the same letter use the same key.

**Example**
```
"aAbBcC"   → 2
"AaAaAaaA" → 0
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static ChangingKeys solution;

TEST(examples) {
    expectEqual(2, solution.countKeyChanges("aAbBcC"));
    expectEqual(0, solution.countKeyChanges("AaAaAaaA"));
    expectEqual(0, solution.countKeyChanges("x"));
}
""",
    versions=[
        dict(
            name='Convert to lower case',
            idea='Convert first, then compare neighbouring letters.',
            approach=r"""
**Library method.** Easy to read and independent of bit patterns.

* Time: **O(n)** — conversion and one pass.
* Space: **O(n)** — the converted string.
""",
            code=r"""
class ChangingKeys {
public:
    int countKeyChanges(const std::string& s) {
        std::string keys = toLowerCase(s);
        int changes = 0;
        for (int i = 1; i < std::ssize(keys); ++i)
            if (keys[i] != keys[i - 1]) ++changes;
        return changes;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const t = s.toLowerCase(); let n = 0; A.step('Convert to lower case.', A.chars('s', s), A.chars('keys', t)); for (let i = 1; i < t.length; i++) { const d = t[i] !== t[i - 1]; if (d) n++; A.step(`${t[i - 1]} and ${t[i]}: ${d ? 'different' : 'equal'}.`, A.chars('keys', t, { hl: { [i - 1]: d ? 'bad' : 'ok', [i]: d ? 'bad' : 'ok' } }), A.vars({ changes: n })); } A.step(`${n} change${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three keys', '"aAbBcC"', () => run('aAbBcC'));
""",
        ),
        dict(
            name='Ignore the case bit',
            idea='Upper and lower case of a letter differ in exactly one bit.',
            approach=r"""
**XOR of neighbours.** In ASCII, `a` and `A` differ only in the bit with value 32. The lower five bits are the number of the letter. If the XOR of two neighbours has no bit set there, they use the same key.

* Time: **O(n)** — one comparison per neighbour pair.
* Space: **O(1)**
""",
            code=r"""
class ChangingKeys {
public:
    int countKeyChanges(const std::string& s) {
        int changes = 0;
        for (int i = 1; i < std::ssize(s); ++i)
            if (((s[i] ^ s[i - 1]) & 31) != 0) ++changes;
        return changes;
    }
};
""",
            trace=r"""
function run(s) {
  let n = 0; const B = c => c.charCodeAt(0).toString(2).padStart(8, '0'); A.step('Compare neighbours without the case bit.', A.chars('s', s)); for (let i = 1; i < s.length; i++) { const d = (s.charCodeAt(i) ^ s.charCodeAt(i - 1)) & 31; if (d) n++; A.step(`${s[i - 1]} and ${s[i]}: ${d ? 'different keys' : 'the same key'}.`, A.chars('s', s, { hl: { [i - 1]: d ? 'bad' : 'ok', [i]: d ? 'bad' : 'ok' } }), A.grid('bits', [[...B(s[i - 1])], [...B(s[i])]], { hl: Object.fromEntries([0, 1].map(r => [`${r},2`, 'alt'])) }), A.vars({ changes: n })); } A.step(`${n} change${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Three keys', '"aAbBcC"', () => run('aAbBcC'));
A.scenario('One key only', '"AaAaA"', () => run('AaAaA'));
""",
        ),
    ],
)
