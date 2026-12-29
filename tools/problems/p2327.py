"""2327. Number of People Aware of a Secret"""

PROBLEM = dict(
    num=2327,
    slug='number-of-people-aware-of-a-secret',
    title='Number of People Aware of a Secret',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
One person learns a secret on day 1. Everybody who learned it shares it with one new person per day, starting `delay` days later, and forgets it after `forget` days (no sharing on that day). Return how many know it at the end of day `n`, modulo `10^9 + 7`.

**Example**
```
n = 6, delay = 2, forget = 4 → 5
n = 4, delay = 1, forget = 3 → 6
```

**Constraints**
* `2 <= n <= 1000`, `1 <= delay < forget <= n`
""",
    test=r"""
static PeopleAwareOfSecret solution;

TEST(examples) {
    expectEqual(5, solution.peopleAwareOfSecret(6, 2, 4));
    expectEqual(6, solution.peopleAwareOfSecret(4, 1, 3));
    expectEqual(653668527, solution.peopleAwareOfSecret(684, 18, 496));
}
""",
    versions=[
        dict(
            name='Distribute into the future',
            idea='Each group adds itself to all days on which it shares.',
            approach=r"""
**Forward DP.** The group of day `d` brings `fresh[d]` new people on each of the days `d + delay` to `d + forget - 1`.

* Time: **O(n · (forget - delay))** — a loop over the sharing days of each group.
* Space: **O(n)** — one number per day.
""",
            code=r"""
class PeopleAwareOfSecret {
public:
    int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1'000'000'007;
        std::vector<long long> fresh(n + 1);
        fresh[1] = 1;
        long long know = 0;
        for (int day = 1; day <= n; ++day) {
            for (int later = day + delay; later < day + forget && later <= n; ++later)
                fresh[later] = (fresh[later] + fresh[day]) % mod;
            if (day + forget > n) know += fresh[day];
        }
        return static_cast<int>(know % mod);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, d, f) {
  const F = new Array(n + 1).fill(0); F[0] = ''; F[1] = 1; let k = 0; A.step('Every group looks ahead.', A.arr('learned on day', F)); for (let t = 1; t <= n; t++) { const h = { [t]: 'cur' }; for (let l = t + d; l < t + f && l <= n; l++) { F[l] += F[t]; h[l] = 'ok'; } const o = t + f > n; if (o) k += F[t]; A.step(`Group of day ${t} (${F[t]}): ${Object.keys(h).length > 1 ? `add it to the days ${t + d} to ${Math.min(n, t + f - 1)}` : 'does not share before the end'}${o ? '; it still knows the secret in the end' : ''}.`, A.arr('learned on day', F, { hl: h }), A.vars({ know: k })); } A.step(`${k} people know it.`, A.text('Result', k, 'ok'));
}
A.scenario('Six days', 'delay = 2, forget = 4', () => run(6, 2, 4));
""",
        ),
        dict(
            name='Running number of sharers',
            idea='Count who learns the secret each day; the number of sharers changes by two values per day.',
            approach=r"""
**Group by day.** `fresh[d]` is the number of people who learn it on day `d`; it equals the number of sharers on that day. From one day to the next, the group from `delay` days ago begins to share and the group from `forget` days ago stops. In the end, the last `forget` groups still know it.

* Time: **O(n)** — constant work per day.
* Space: **O(n)** — one number per day.
""",
            code=r"""
class PeopleAwareOfSecret {
public:
    int peopleAwareOfSecret(int n, int delay, int forget) {
        int mod = 1'000'000'007;
        std::vector<long long> fresh(n + 1);
        fresh[1] = 1;
        long long sharing = 0, know = 0;
        for (int day = 2; day <= n; ++day) {
            if (day > delay) sharing += fresh[day - delay];
            if (day > forget) sharing += mod - fresh[day - forget];
            fresh[day] = sharing %= mod;
        }
        for (int day = n - forget + 1; day <= n; ++day) know += fresh[day];
        return static_cast<int>(know % mod);
    }
};
""",
            trace=r"""
function run(n, d, f) {
  const F = new Array(n + 1).fill(''); F[1] = 1; let s = 0; A.step('On day 1, one person learns the secret.', A.arr('learned on day', F), A.vars({ delay: d, forget: f })); for (let t = 2; t <= n; t++) { const a = t > d ? F[t - d] : 0, b = t > f ? F[t - f] : 0; s += a - b; F[t] = s; A.step(`Day ${t}: ${a} begin to share, ${b} forget it. ${s} share it with a new person.`, A.arr('learned on day', F, { hl: { ...(t > d ? { [t - d]: 'ok' } : {}), ...(t > f ? { [t - f]: 'bad' } : {}), [t]: 'cur' } }), A.vars({ sharing: s })); } const L = F.slice(n - f + 1), r = L.reduce((x, y) => x + y); A.step(`The last ${f} groups still know it: ${L.join(' + ')} = ${r}.`, A.arr('learned on day', F, { range: [n - f + 1, n] }), A.text('Result', r, 'ok'));
}
A.scenario('Six days', 'delay = 2, forget = 4', () => run(6, 2, 4));
A.scenario('Eight days', 'delay = 1, forget = 3', () => run(8, 1, 3));
""",
        ),
    ],
)
