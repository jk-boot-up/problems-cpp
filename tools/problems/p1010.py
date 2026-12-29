"""1010. Pairs of Songs With Total Durations Divisible by 60"""

PROBLEM = dict(
    num=1010,
    slug='pairs-of-songs-with-total-durations-divisible-by-60',
    title='Pairs of Songs With Total Durations Divisible by 60',
    diff='Medium',
    topic='Counting',
    spec=r"""
Return the number of pairs `i < j` for which `time[i] + time[j]` is divisible by 60.

**Example**
```
[30,20,150,100,40] → 3
[60,60,60]         → 3
```

**Constraints**
* `1 <= time.length <= 6 * 10^4`, `1 <= time[i] <= 500`
""",
    test=r"""
static PairsDivisibleBy60 solution;

TEST(examples) {
    expectEqual(3, solution.numPairsDivisibleBy60({30, 20, 150, 100, 40}));
    expectEqual(3, solution.numPairsDivisibleBy60({60, 60, 60}));
    expectEqual(0, solution.numPairsDivisibleBy60({1}));
    expectEqual(1,
                solution.numPairsDivisibleBy60({418, 204, 77, 278, 239, 457, 284, 263, 372, 279, 476, 416, 360, 18}));
}
""",
    versions=[
        dict(
            name='Check all pairs',
            idea='Add every two durations and test the sum.',
            approach=r"""
**Brute force.** Two nested loops over `i < j`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class PairsDivisibleBy60 {
public:
    int numPairsDivisibleBy60(const std::vector<int>& time) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(time); ++i)
            for (int j = i + 1; j < std::ssize(time); ++j)
                if ((time[i] + time[j]) % 60 == 0) ++pairs;
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let p = 0; A.step('Test every pair.', A.arr('time', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const ok = (x + y) % 60 === 0; if (ok) p++; A.step(`${x} + ${y} = ${x + y}: ${ok ? 'divisible' : `remainder ${(x + y) % 60}`}.`, A.arr('time', a, { hl: { [i]: ok ? 'ok' : 'cur', [j]: ok ? 'ok' : 'bad' } }), A.vars({ pairs: p })); })); A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Different remainders', '[30,20,150,100,40]', () => run([30, 20, 150, 100, 40]));
""",
        ),
        dict(
            name='Count remainders',
            idea='Two durations fit if their remainders modulo 60 add up to 0 or 60.',
            approach=r"""
**Partner remainder.** A song with remainder `r` needs an earlier song with remainder `(60 - r) % 60`. Keep a counter per remainder of the songs seen so far; add the partner count, then count the song itself.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 60 counters.
""",
            code=r"""
class PairsDivisibleBy60 {
public:
    int numPairsDivisibleBy60(const std::vector<int>& time) {
        std::vector<int> count(60);
        int pairs = 0;
        for (int t : time) {
            pairs += count[(60 - t % 60) % 60];
            ++count[t % 60];
        }
        return pairs;
    }
};
""",
            trace=r"""
function run(a) {
  const c = {}; let p = 0; A.step('Only the remainder modulo 60 matters.', A.arr('time', a), A.arr('remainder', a.map(x => x % 60))); a.forEach((t, i) => { const r = t % 60, q = (60 - r) % 60, n = c[q] || 0; p += n; c[r] = (c[r] || 0) + 1; A.step(`${t} has remainder ${r} and needs ${q}: ${n} earlier song${n === 1 ? '' : 's'}.`, A.arr('time', a, { hl: { [i]: 'cur', ...Object.fromEntries(a.slice(0, i).flatMap((x, k) => (x % 60 === q ? [[k, 'ok']] : []))) } }), A.map('songs per remainder', c), A.vars({ pairs: p })); });
  A.step(`${p} pairs.`, A.text('Result', p, 'ok'));
}
A.scenario('Different remainders', '[30,20,150,100,40]', () => run([30, 20, 150, 100, 40]));
A.scenario('Full minutes', '[60,60,60]', () => run([60, 60, 60]));
""",
        ),
    ],
)
