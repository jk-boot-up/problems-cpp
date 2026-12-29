"""2380. Time Needed to Rearrange a Binary String"""

PROBLEM = dict(
    num=2380,
    slug='time-needed-to-rearrange-a-binary-string',
    title='Time Needed to Rearrange a Binary String',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
In one second, every occurrence of `"01"` is replaced by `"10"` at the same time. Return after how many seconds no `"01"` is left.

**Example**
```
"0110101" → 4
"11100"   → 0
```

**Constraints**
* `1 <= s.length <= 1000`
""",
    test=r"""
static RearrangeBinaryString solution;

TEST(examples) {
    expectEqual(4, solution.secondsToRemoveOccurrences("0110101"));
    expectEqual(0, solution.secondsToRemoveOccurrences("11100"));
    expectEqual(3, solution.secondsToRemoveOccurrences("0001"));
    expectEqual(3, solution.secondsToRemoveOccurrences("0111"));
}
""",
    versions=[
        dict(
            name='Replace second by second',
            idea='Let replace do the simultaneous step until nothing changes.',
            approach=r"""
**Simulation.** `replace` goes from left to right and never uses a replaced character again, which is exactly the simultaneous step.

* Time: **O(n²)** — up to `n` seconds with one pass each.
* Space: **O(n)** — the current string.
""",
            code=r"""
class RearrangeBinaryString {
public:
    int secondsToRemoveOccurrences(std::string s) {
        int time = 0;
        for (; s.find("01") != std::string::npos; ++time) s = replaceAll(s, "01", "10");
        return time;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let t = 0; A.step('Replace every 01 at the same time.', A.chars('s', s)); const H = (u, c) => { const h = {}; for (let i = 0; i + 1 < u.length; i++) if (u[i] === '0' && u[i + 1] === '1') h[i] = h[i + 1] = c; return h; }; while (s.includes('01')) { const h = H(s, 'cur'); A.step(`${Object.keys(h).length / 2} place${Object.keys(h).length > 2 ? 's' : ''} with 01.`, A.chars('s', s, { hl: h }), A.vars({ time: t })); s = s.replaceAll('01', '10'); t++; A.step(`After second ${t}.`, A.chars('s', s, { hl: Object.fromEntries(Object.keys(h).map(k => [k, 'ok'])) }), A.vars({ time: t })); } A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Ones hold each other up', '"0110101"', () => run('0110101'));
""",
        ),
        dict(
            name='Arrival time of each one',
            idea='Each 1 must pass all zeros before it, and it may be held up by the 1 in front.',
            approach=r"""
**The last 1 decides.** A 1 with `z` zeros before it needs at least `z` steps. It must also arrive at least one second after the 1 before it, since they cannot move through each other. So `time = max(time + 1, z)` for each 1 that has zeros before it.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class RearrangeBinaryString {
public:
    int secondsToRemoveOccurrences(const std::string& s) {
        int zeros = 0, time = 0;
        for (char c : s) {
            if (c == '0') ++zeros;
            else if (zeros > 0) time = std::max(time + 1, zeros);
        }
        return time;
    }
};
""",
            trace=r"""
function run(s) {
  let z = 0, t = 0; A.step('Follow the ones from left to right.', A.chars('s', s)); [...s].forEach((c, i) => { let m; if (c === '0') m = `One more zero: ${++z}.`; else if (!z) m = 'This 1 is in its place already.'; else { const w = t + 1 > z; m = w ? `This 1 passes ${z} zero${z > 1 ? 's' : ''}, but waits behind the 1 before it: ${t + 1} seconds.` : `This 1 passes ${z} zero${z > 1 ? 's' : ''}: ${z} second${z > 1 ? 's' : ''}.`; t = Math.max(t + 1, z); } A.step(m, A.chars('s', s, { hl: { [i]: c === '1' ? 'ok' : 'cur' } }), A.vars({ zeros: z, time: t })); }); A.step(`${t} second${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Ones hold each other up', '"0110101"', () => run('0110101'));
A.scenario('Many zeros first', '"100010"', () => run('100010'));
""",
        ),
    ],
)
