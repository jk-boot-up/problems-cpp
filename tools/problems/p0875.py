"""875. Koko Eating Bananas"""

PROBLEM = dict(
    num=875,
    slug='koko-eating-bananas',
    title='Koko Eating Bananas',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Koko eats bananas from `piles` at `k` bananas per hour, finishing one pile before moving on (an hour with fewer than `k` left in a pile is
still a full hour). Return the minimum `k` that lets her finish within `h` hours.

**Example**
```
piles = [3,6,7,11], h = 8 → 4,   piles = [30,11,23,4,20], h = 5 → 30
```

**Constraints**
* `piles.length <= h <= 10^9`; `1 <= piles[i] <= 10^9`
""",
    test=r"""
static KokoEatingBananas solution;

TEST(examples) {
    expectEqual(4, solution.minEatingSpeed({3, 6, 7, 11}, 8));
    expectEqual(30, solution.minEatingSpeed({30, 11, 23, 4, 20}, 5));
    expectEqual(23, solution.minEatingSpeed({30, 11, 23, 4, 20}, 6));
}

TEST(huge) { expectEqual(2, solution.minEatingSpeed({1000000000, 1000000000}, 1000000000)); }
""",
    versions=[
        dict(
            name='Try every speed',
            idea='Begin with one banana per hour and go up until the time is enough.',
            approach=r"""
**Linear search.** The first sufficient speed is the answer. For large piles, this tests far too many speeds.

* Time: **O(n · M)** — `M` is the answer, at most the largest pile.
* Space: **O(1)**
""",
            code=r"""
class KokoEatingBananas {
public:
    int minEatingSpeed(const std::vector<int>& piles, int h) {
        int speed = 1;
        while (hours(piles, speed) > h) ++speed;
        return speed;
    }

private:
    long long hours(const std::vector<int>& piles, int speed) {
        long long hours = 0;
        for (int pile : piles) hours += (pile - 1) / speed + 1;
        return hours;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P, h) {
  A.step(`At most ${h} hours.`, A.arr('piles', P)); for (let k = 1; ; k++) { const H = P.map(p => Math.ceil(p / k)), s = H.reduce((a, b) => a + b), o = s <= h; A.step(`Speed ${k}: ${H.join(' + ')} = ${s} hours, ${o ? 'fast enough' : 'too slow'}.`, A.arr('piles', P), A.arr('hours', H, { hl: Object.fromEntries(H.map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ speed: k })); if (o) { A.step(`${k} bananas per hour.`, A.text('Result', k, 'ok')); return; } }
}
A.scenario('Eight hours', 'piles = [3,6,7,11]', () => run([3, 6, 7, 11], 8));
A.scenario('One hour per pile', 'piles = [5,2,7], h = 3', () => run([5, 2, 7], 3));
""",
        ),
        dict(
            name='Binary search on the answer',
            idea='Binary-search the eating speed: a faster speed never needs more hours.',
            approach=r"""
**Monotone predicate.** Hours needed at speed `k` is `Σ ceil(p / k)`, which only decreases as `k` grows. Binary-search the smallest `k`
in `[1, max(piles)]` with `hours <= h` (sum in a `long long`).

* Time: **O(n log M)** — M is the largest pile.
* Space: **O(1)** — a few variables.
""",
            code=r"""
class KokoEatingBananas {
public:
    int minEatingSpeed(const std::vector<int>& piles, int h) {
        int lo = 1, hi = *std::max_element(piles.begin(), piles.end());
        while (lo < hi) {
            int k = std::midpoint(lo, hi);
            long long hours = 0;
            for (int p : piles) hours += (p - 1) / k + 1;  // ceil(p / k) without overflow
            if (hours <= h) hi = k;
            else lo = k + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(piles, h) {
  let lo = 1, hi = Math.max(...piles);
  A.step(`Search speeds from ${lo} to ${hi}. Faster speeds never need more hours.`, A.arr('piles', piles), A.vars({ h, lo, hi }));
  while (lo < hi) {
    const k = (lo + hi) >> 1, per = piles.map(p => Math.ceil(p / k)), hours = per.reduce((s, x) => s + x, 0);
    A.step(`Speed ${k}: hours per pile [${per}] = ${hours}. ${hours <= h ? `Within ${h}, so try slower.` : `More than ${h}, so go faster.`}`, A.arr('hours per pile', per, { hl: Object.fromEntries(per.map((_, i) => [i, hours <= h ? 'ok' : 'bad'])) }), A.vars({ h, lo, hi, k }));
    if (hours <= h) hi = k; else lo = k + 1;
  }
  A.step(`The slowest speed that works is ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('h = 8', 'piles = [3,6,7,11]', () => run([3, 6, 7, 11], 8));
""",
        ),
    ],
)
