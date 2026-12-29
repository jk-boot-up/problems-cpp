"""473. Matchsticks to Square"""

PROBLEM = dict(
    num=473,
    slug='matchsticks-to-square',
    title='Matchsticks to Square',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
All matchsticks must be used exactly once, without breaking, to form one square. Return whether this is possible.

**Example**
```
[1,1,2,2,2] → true
[3,3,3,3,4] → false
```

**Constraints**
* `1 <= n <= 15`, lengths up to `10^8`
""",
    test=r"""
static MatchstickSquare solution;

TEST(examples) {
    expectTrue(solution.makesquare({1, 1, 2, 2, 2}));
    expectFalse(solution.makesquare({3, 3, 3, 3, 4}));
    expectFalse(solution.makesquare({1, 2, 3}));
    expectTrue(solution.makesquare({5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3}));
}
""",
    versions=[
        dict(
            name='Try a side for each stick',
            idea='Place the longest sticks first and go back when a side becomes too long.',
            approach=r"""
**Backtracking.** Long sticks first make wrong ways fail early. If two sides are equally full, trying the second one brings nothing new.

* Time: **O(4^n)** — four sides for each stick, far fewer with the two tricks.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MatchstickSquare {
public:
    bool makesquare(const std::vector<int>& matchsticks) {
        int total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        std::vector<int> sorted = matchsticks;
        std::sort(sorted.begin(), sorted.end());
        std::vector<int> sides(4);
        return place(sorted, static_cast<int>(sorted.size()) - 1, sides, total / 4);
    }

private:
    bool place(const std::vector<int>& sticks, int i, std::vector<int>& sides, int length) {
        if (i < 0) return true;  // the total fits, so all sides are full
        for (int s = 0; s < 4; ++s) {
            bool sameAsBefore = false;
            for (int p = 0; p < s; ++p) sameAsBefore |= sides[p] == sides[s];
            if (sameAsBefore || sides[s] + sticks[i] > length) continue;
            sides[s] += sticks[i];
            if (place(sticks, i - 1, sides, length)) return true;
            sides[s] -= sticks[i];
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const t = a.reduce((x, y) => x + y), L = t / 4, S = [0, 0, 0, 0], b = a.slice().sort((x, y) => y - x); A.step(`Sort the sticks, longest first. Each side needs ${L}.`, A.arr('sticks', b)); const f = i => { if (i === b.length) return true; for (let s = 0; s < 4; s++) { if (S.indexOf(S[s]) < s || S[s] + b[i] > L) continue; S[s] += b[i]; A.step(`Stick ${b[i]} goes to side ${s}.`, A.arr('sticks', b, { hl: { [i]: 'cur' } }), A.arr('sides', S, { hl: { [s]: S[s] === L ? 'ok' : 'cur' } })); if (f(i + 1)) return true; S[s] -= b[i]; A.step(`Take ${b[i]} back from side ${s}.`, A.arr('sticks', b, { hl: { [i]: 'bad' } }), A.arr('sides', S)); } return false; }; const o = f(0); A.step(o ? 'All sides are full.' : 'No distribution works.', A.arr('sides', S), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A square', '[1,1,2,2,2]', () => run([1, 1, 2, 2, 2]));
A.scenario('Going back is needed', '[1,1,2,3,3,4,4,2]', () => run([1, 1, 2, 3, 3, 4, 4, 2]));
""",
        ),
        dict(
            name='DP over used sticks',
            idea='Fill the sides one after another; the set of used sticks already determines how full the current side is.',
            approach=r"""
**Bitmask DP.** The sum of the used sticks modulo the side length is the filled part of the current side. `filled[mask]` is this value, or -1 if the set cannot be placed without crossing a corner. From each reachable set, add every stick that still fits.

* Time: **O(n · 2^n)** — `n` sticks for each set.
* Space: **O(2^n)** — one value per set.
""",
            code=r"""
class MatchstickSquare {
public:
    bool makesquare(const std::vector<int>& matchsticks) {
        int n = std::ssize(matchsticks), total = 0;
        for (int m : matchsticks) total += m;
        if (total % 4 != 0) return false;
        int side = total / 4;
        std::vector<int> filled(1 << n, -1);
        filled[0] = 0;
        for (int mask = 0; mask < 1 << n; ++mask) {
            if (filled[mask] < 0) continue;
            for (int i = 0; i < n; ++i) {
                if (((mask >> i) & 1) == 1 || filled[mask] + matchsticks[i] > side) continue;
                filled[mask | (1 << i)] = (filled[mask] + matchsticks[i]) % side;
            }
        }
        return filled[(1 << n) - 1] == 0;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, t = a.reduce((x, y) => x + y), s = t / 4; A.step(`Total length ${t}.`, A.arr('sticks', a)); if (t % 4) { A.step(`${t} is not a multiple of 4.`, A.text('Result', false, 'bad')); return; } const F = { 0: 0 }; let c = 0; A.step(`Each side must have length ${s}.`, A.arr('sticks', a)); for (let m = 0; m < 1 << n; m++) { if (!(m in F)) continue; const N = []; for (let i = 0; i < n; i++) if (!((m >> i) & 1) && F[m] + a[i] <= s) { F[m | (1 << i)] = (F[m] + a[i]) % s; N.push(a[i]); } c++; A.step(`This set fills ${F[m]} of the current side. ${N.length ? `Fitting: ${N.join(', ')}` : m === (1 << n) - 1 ? 'All sticks are used' : 'No other stick fits'}.`, A.arr('sticks', a, { hl: Object.fromEntries(a.map((_, i) => [i, (m >> i) & 1 ? 'ok' : a[i] + F[m] <= s ? 'cur' : ''])) }), A.vars({ filled: F[m], 'reachable sets': Object.keys(F).length })); } const o = F[(1 << n) - 1] === 0; A.step(o ? 'The set of all sticks is reachable.' : 'The set of all sticks is not reachable.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A square', '[1,1,2,2,2]', () => run([1, 1, 2, 2, 2]));
A.scenario('Sides do not work out', '[3,3,3,3,4]', () => run([3, 3, 3, 3, 4]));
""",
        ),
    ],
)
