"""495. Teemo Attacking"""

PROBLEM = dict(
    num=495,
    slug='teemo-attacking',
    title='Teemo Attacking',
    diff='Easy',
    topic='Array',
    spec=r"""
An attack at second `t` poisons during `[t, t + duration - 1]`; a new attack restarts the timer. `timeSeries` is sorted. Return the total number of poisoned seconds.

**Example**
```
[1,4], duration = 2 → 4
[1,2], duration = 2 → 3
```

**Constraints**
* `1 <= timeSeries.length <= 10^4`, values up to `10^7`
""",
    test=r"""
static PoisonedDuration solution;

TEST(examples) {
    expectEqual(4, solution.findPoisonedDuration({1, 4}, 2));
    expectEqual(3, solution.findPoisonedDuration({1, 2}, 2));
    expectEqual(0, solution.findPoisonedDuration({1, 2}, 0));
    expectEqual(5, solution.findPoisonedDuration({3}, 5));
}
""",
    versions=[
        dict(
            name='Merge intervals',
            idea='Keep the end of the current poisoning and count only new seconds.',
            approach=r"""
**Interval view.** An attack adds the seconds from `max(end, t)` to `t + duration`. This also works when durations differ between attacks.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PoisonedDuration {
public:
    int findPoisonedDuration(const std::vector<int>& timeSeries, int duration) {
        int total = 0, end = 0;
        for (int t : timeSeries) {
            total += t + duration - std::max(end, t);
            end = t + duration;
        }
        return total;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(t, d) {
  let e = 0, s = 0; A.step('Remember until when the poison lasts.', A.arr('attacks', t)); t.forEach((x, i) => { const f = Math.max(e, x), n = x + d - f; s += n; A.step(`Attack at ${x}: poison until ${x + d}. ${e > x ? `Up to ${e} was counted already` : 'All of it is new'}: add ${n}.`, A.arr('attacks', t, { hl: { [i]: 'cur' } }), A.vars({ end: x + d, total: s })); e = x + d; }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Overlap and gap', 'duration 3', () => run([1, 3, 8], 3));
""",
        ),
        dict(
            name='Add the time until the next attack',
            idea='Each attack poisons for the full duration or until the next attack, whichever is shorter.',
            approach=r"""
**Gaps.** Between two attacks, `min(gap, duration)` seconds are poisoned. The last attack always counts completely.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PoisonedDuration {
public:
    int findPoisonedDuration(const std::vector<int>& timeSeries, int duration) {
        int total = duration;
        for (int i = 1; i < std::ssize(timeSeries); ++i) total += std::min(duration, timeSeries[i] - timeSeries[i - 1]);
        return total;
    }
};
""",
            trace=r"""
function run(t, d) {
  const E = t.at(-1) + d, L = new Array(E).fill(''); let s = 0; t.forEach(x => (L[x] = '⚔')); const P = {}; const V = () => A.arr('seconds (⚔ attack)', L, { hl: { ...P } }); A.step(`Each attack poisons for ${d} seconds.`, V()); t.forEach((x, i) => { const n = i + 1 < t.length ? Math.min(d, t[i + 1] - x) : d; s += n; for (let k = 0; k < n; k++) P[x + k] = 'ok'; A.step(i + 1 < t.length ? `Attack at ${x}: the next one comes after ${t[i + 1] - x} s, so add ${n}.` : `Last attack at ${x}: add the full ${d}.`, V(), A.vars({ total: s })); }); A.step(`${s} seconds.`, A.text('Result', s, 'ok'));
}
A.scenario('Overlap and gap', 'duration 3', () => run([1, 3, 8], 3));
A.scenario('Two separate attacks', 'duration 2', () => run([1, 4], 2));
""",
        ),
    ],
)
