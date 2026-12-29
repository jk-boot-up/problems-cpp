"""1888. Minimum Number of Flips to Make the Binary String Alternating"""

PROBLEM = dict(
    num=1888,
    slug='minimum-number-of-flips-to-make-the-binary-string-alternating',
    title='Minimum Number of Flips to Make the Binary String Alternating',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Two operations are allowed on the binary string `s`: move the first character to the end (free), or flip any character (cost 1). Return the lowest cost to make `s` alternating.

**Example**
```
"111000" → 2
"010"    → 0
"1110"   → 1
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static AlternatingRotation solution;

TEST(examples) {
    expectEqual(2, solution.minFlips("111000"));
    expectEqual(0, solution.minFlips("010"));
    expectEqual(1, solution.minFlips("1110"));
    expectEqual(0, solution.minFlips("01001"));
    expectEqual(0, solution.minFlips("1"));
}
""",
    versions=[
        dict(
            name='Count for each rotation',
            idea='Compare every rotation with the pattern from the start.',
            approach=r"""
**Brute force.** `(r + i) mod n` reads the rotated string without building it.

* Time: **O(n²)** — `n` rotations with `n` comparisons each.
* Space: **O(1)**
""",
            code=r"""
class AlternatingRotation {
public:
    int minFlips(const std::string& s) {
        int n = std::ssize(s), best = n;
        for (int r = 0; r < n; ++r) {
            int wrong = 0;
            for (int i = 0; i < n; ++i)
                if (s[(r + i) % n] - '0' != i % 2) ++wrong;
            best = std::min(best, std::min(wrong, n - wrong));
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  const n = s.length, P = [...s].map((_, i) => i % 2); let b = n; A.step('Compare each rotation with 0101….', A.chars('s', s), A.chars('pattern', P)); for (let r = 0; r < n; r++) { const t = s.slice(r) + s.slice(0, r), w = [...t].filter((c, i) => +c !== i % 2).length; b = Math.min(b, w, n - w); A.step(`${t}: ${w} wrong, or ${n - w} for the opposite pattern.`, A.chars('rotation', t, { hl: Object.fromEntries([...t].map((c, i) => [i, +c !== i % 2 ? 'bad' : 'ok'])) }), A.chars('pattern', P), A.vars({ best: b })); } A.step(`${b} flip${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('A rotation solves it', '"01001"', () => run('01001'));
""",
        ),
        dict(
            name='Rotate the counter, not the string',
            idea='Moving a character to the end changes the number of wrong places by at most one.',
            approach=r"""
**Window over the doubled string.** Count the characters that differ from `0101…`. The other pattern `1010…` differs at all other places, so its cost is `n - wrong`. A rotation removes index `i` and adds the same character at index `i + n`. For even `n`, nothing changes; for odd `n`, the character now belongs to the other parity.

* Time: **O(n)** — constant work per rotation.
* Space: **O(1)**
""",
            code=r"""
class AlternatingRotation {
public:
    int minFlips(const std::string& s) {
        int n = std::ssize(s), wrong = 0;
        for (int i = 0; i < n; ++i)
            if (s[i] - '0' != i % 2) ++wrong;
        int best = std::min(wrong, n - wrong);
        for (int i = 0; i < n; ++i) {
            int bit = s[i] - '0';
            if (bit != i % 2) --wrong;
            if (bit != (i + n) % 2) ++wrong;
            best = std::min(best, std::min(wrong, n - wrong));
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  const n = s.length, D = s + s, W = (i, p) => +D[i] !== (i + p) % 2; let b = n; A.step('Rotations of s are windows in s + s.', A.chars('s + s', D)); for (let r = 0; r < n; r++) { const h = {}; let w = 0; for (let i = r; i < r + n; i++) if (W(i, 0)) w++; const q = w <= n - w ? 0 : 1; for (let i = r; i < r + n; i++) h[i] = W(i, q) ? 'bad' : 'ok'; b = Math.min(b, w, n - w); A.step(`Rotation by ${r}: ${w} differ from 0101…, ${n - w} from 1010….`, A.chars('s + s', D, { range: [r, r + n - 1], hl: h }), A.vars({ best: b })); } A.step(`${b} flip${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('A rotation solves it', '"01001"', () => run('01001'));
A.scenario('Even length', '"111000"', () => run('111000'));
""",
        ),
    ],
)
