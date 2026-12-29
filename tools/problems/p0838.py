"""838. Push Dominoes"""

PROBLEM = dict(
    num=838,
    slug='push-dominoes',
    title='Push Dominoes',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`L` and `R` are dominoes pushed to the left or right at the same time, `.` stands upright. Falling dominoes push their neighbours second by second; if one is hit from both sides at once, it stays upright. Return the final state.

**Example**
```
"RR.L"           → "RR.L"
".L.R...LR..L.." → "LL.RR.LLRRLL.."
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static PushDominoes solution;

TEST(examples) {
    expectEqual("RR.L", solution.pushDominoes("RR.L"));
    expectEqual("LL.RR.LLRRLL..", solution.pushDominoes(".L.R...LR..L.."));
    expectEqual("...", solution.pushDominoes("..."));
    expectEqual("RRR", solution.pushDominoes("R.."));
}
""",
    versions=[
        dict(
            name='Second by second',
            idea='Simulate the falling until nothing changes.',
            approach=r"""
**Simulation.** In each second, an upright domino falls if exactly one neighbour that is falling pushes it. All changes happen at once, so read from the old state and write to a new one.

* Time: **O(n²)** — up to `n` seconds.
* Space: **O(n)** — two states.
""",
            code=r"""
class PushDominoes {
public:
    std::string pushDominoes(const std::string& dominoes) {
        std::string now = dominoes;
        for (bool changed = true; changed;) {
            changed = false;
            std::string next = now;
            for (int i = 0; i < std::ssize(now); ++i) {
                if (now[i] != '.') continue;
                bool fromLeft = i > 0 && now[i - 1] == 'R', fromRight = i + 1 < std::ssize(now) && now[i + 1] == 'L';
                if (fromLeft == fromRight) continue;
                next[i] = fromLeft ? 'R' : 'L';
                changed = true;
            }
            now = std::move(next);
        }
        return now;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let d = [...s]; A.step('The pushes at the beginning.', A.chars('dominoes', d)); for (let t = 1; ; t++) { const n = d.slice(), h = {}; d.forEach((c, i) => { if (c !== '.') return; const a = d[i - 1] === 'R', b = d[i + 1] === 'L'; if (a && b) h[i] = 'bad'; if (a === b) return; n[i] = a ? 'R' : 'L'; h[i] = 'ok'; }); const c = Object.values(h).filter(x => x === 'ok').length; if (!c) break; d = n; A.step(`Second ${t}: ${c} fall${c === 1 ? 's' : ''}.`, A.chars('dominoes', d, { hl: h })); } A.step('Nothing moves any more.', A.chars('dominoes', d)); A.step('Final state.', A.text('Result', d.join(''), 'ok'));
}
A.scenario('Longer gap', '"R......L.L..R"', () => run('R......L.L..R'));
""",
        ),
        dict(
            name='Fill between two pushes',
            idea='What happens between two pushed dominoes depends only on these two.',
            approach=r"""
**Four cases.** Imagine an `L` before the start and an `R` after the end. Between equal pushes, everything falls in this direction. Between `L … R`, nothing happens. Between `R … L`, both halves fall towards each other; with an odd number, the middle one stays.

* Time: **O(n)** — each gap is filled once.
* Space: **O(n)** — the result.
""",
            code=r"""
class PushDominoes {
public:
    std::string pushDominoes(const std::string& dominoes) {
        std::string d = dominoes;
        int n = std::ssize(d);
        for (int left = -1, i = 0; i <= n; ++i) {
            if (i < n && d[i] == '.') continue;
            char a = left < 0 ? 'L' : d[left], b = i == n ? 'R' : d[i];
            if (a == b) std::fill(d.begin() + left + 1, d.begin() + i, a);
            else if (a == 'R') {
                for (int l = left + 1, r = i - 1; l < r; ++l, --r) {
                    d[l] = 'R';
                    d[r] = 'L';
                }
            }
            left = i;
        }
        return d;
    }
};
""",
            trace=r"""
function run(s) {
  const d = [...s], n = d.length; let l = -1; A.step('Look at the gaps between pushed dominoes.', A.chars('dominoes', d)); for (let i = 0; i <= n; i++) { if (d[i] === '.') continue; const a = l < 0 ? 'L' : d[l], b = i === n ? 'R' : d[i], g = i - l - 1, h = {}; if (g) { let t; if (a === b) { for (let j = l + 1; j < i; j++) { d[j] = a; h[j] = 'ok'; } t = `Between ${a} and ${b}: all fall to the ${a === 'L' ? 'left' : 'right'}`; } else if (a === 'R') { for (let p = l + 1, q = i - 1; p < q; p++, q--) { d[p] = 'R'; d[q] = 'L'; h[p] = 'ok'; h[q] = 'alt'; } if (g % 2) h[(l + i) / 2] = 'bad'; t = `Between R and L: both sides fall inwards${g % 2 ? ', the middle one stays' : ''}`; } else { for (let j = l + 1; j < i; j++) h[j] = 'bad'; t = 'Between L and R: nobody pushes'; } A.step(`${t}.`, A.chars('dominoes', d, { hl: { ...h, [l]: 'cur', [i]: 'cur' } })); } l = i; } A.step('Final state.', A.text('Result', d.join(''), 'ok'));
}
A.scenario('All cases', '".L.R...LR..L.."', () => run('.L.R...LR..L..'));
A.scenario('Ends fall outwards', '"..L..R...R."', () => run('..L..R...R.'));
""",
        ),
    ],
)
