"""2381. Shifting Letters II"""

PROBLEM = dict(
    num=2381,
    slug='shifting-letters-ii',
    title='Shifting Letters II',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`shifts[i] = [start, end, direction]` moves the letters from `start` to `end` (inclusive) one step forward (1) or backward (0) in the alphabet, wrapping around. Return the final string.

**Example**
```
"abc", [[0,1,0],[1,2,1],[0,2,1]] → "ace"
"dztz", [[0,0,0],[1,1,1]]        → "catz"
```

**Constraints**
* up to `5 * 10^4` letters and shifts
""",
    test=r"""
static ShiftingLetters solution;

TEST(examples) {
    expectEqual("ace", solution.shiftingLetters("abc", {{0, 1, 0}, {1, 2, 1}, {0, 2, 1}}));
    expectEqual("catz", solution.shiftingLetters("dztz", {{0, 0, 0}, {1, 1, 1}}));
    expectEqual("za", solution.shiftingLetters("az", {{0, 0, 0}, {1, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Shift letter by letter',
            idea='Carry out every shift on the whole range.',
            approach=r"""
**Direct simulation.** Change each letter of the range by one step.

* Time: **O(n · q)** — `q` shifts, up to `n` letters each.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ShiftingLetters {
public:
    std::string shiftingLetters(const std::string& s, const std::vector<std::vector<int>>& shifts) {
        std::string a = s;
        for (const std::vector<int>& q : shifts) {
            for (int i = q[0]; i <= q[1]; ++i) {
                if (q[2] == 1) a[i] = a[i] == 'z' ? 'a' : static_cast<char>(a[i] + 1);
                else a[i] = a[i] == 'a' ? 'z' : static_cast<char>(a[i] - 1);
            }
        }
        return a;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, Q) {
  const o = [...s]; A.step('Carry out the shifts one after another.', A.chars('s', o)); for (const [a, b, k] of Q) for (let i = a; i <= b; i++) { const c = o[i]; o[i] = String.fromCharCode(97 + (c.charCodeAt(0) - 97 + (k ? 1 : 25)) % 26); A.step(`Range ${a} to ${b} ${k ? 'forward' : 'backward'}: ${c} becomes ${o[i]}.`, A.chars('s', o, { range: [a, b], hl: { [i]: 'ok' } })); } A.step('Done.', A.text('Result', o.join(''), 'ok'));
}
A.scenario('Overlapping ranges', '"abc"', () => run('abc', [[0, 1, 0], [1, 2, 1], [0, 2, 1]]));
""",
        ),
        dict(
            name='Difference array',
            idea='Each range changes only two entries; a running sum gives the shift of every letter.',
            approach=r"""
**Mark the borders.** Add ±1 at `start` and take it back at `end + 1`. The prefix sum up to `i` is the total shift of letter `i`; reduce it modulo 26 to a number from 0 to 25.

* Time: **O(n + q)** — `q` shifts, one pass over the string.
* Space: **O(n)** — the difference array.
""",
            code=r"""
class ShiftingLetters {
public:
    std::string shiftingLetters(const std::string& s, const std::vector<std::vector<int>>& shifts) {
        std::vector<int> change(s.size() + 1);
        for (const std::vector<int>& q : shifts) {
            int by = q[2] == 1 ? 1 : -1;
            change[q[0]] += by;
            change[q[1] + 1] -= by;
        }
        std::string out = s;
        int shift = 0;
        for (int i = 0; i < std::ssize(out); ++i) {
            shift += change[i];
            out[i] = static_cast<char>('a' + (((out[i] - 'a' + shift) % 26 + 26) % 26));
        }
        return out;
    }
};
""",
            trace=r"""
function run(s, Q) {
  const d = new Array(s.length + 1).fill(0), o = [...s]; A.step('Record only where each shift begins and ends.', A.chars('s', s), A.arr('change', d)); for (const [a, b, k] of Q) { const x = k ? 1 : -1; d[a] += x; d[b + 1] -= x; A.step(`Letters ${a} to ${b} ${k ? 'forward' : 'backward'}: ${x > 0 ? '+1' : '−1'} at ${a}, ${x > 0 ? '−1' : '+1'} at ${b + 1}.`, A.chars('s', s, { range: [a, b] }), A.arr('change', d, { hl: { [a]: 'cur', [b + 1]: 'alt' } })); } let t = 0; for (let i = 0; i < s.length; i++) { t += d[i]; o[i] = String.fromCharCode(97 + ((s.charCodeAt(i) - 97 + t) % 26 + 26) % 26); A.step(`Total shift ${t}: ${s[i]} becomes ${o[i]}.`, A.arr('change', d, { hl: { [i]: 'cur' } }), A.chars('result', o, { hl: { [i]: 'ok' } }), A.vars({ shift: t })); } A.step('Done.', A.text('Result', o.join(''), 'ok'));
}
A.scenario('Overlapping ranges', '"abc"', () => run('abc', [[0, 1, 0], [1, 2, 1], [0, 2, 1]]));
A.scenario('Around the end of the alphabet', '"zaby"', () => run('zaby', [[0, 1, 1], [1, 1, 0], [1, 1, 0], [3, 3, 1]]));
""",
        ),
    ],
)
