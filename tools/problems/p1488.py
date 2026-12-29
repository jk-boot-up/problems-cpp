"""1488. Avoid Flood in The City"""

PROBLEM = dict(
    num=1488,
    slug='avoid-flood-in-the-city',
    title='Avoid Flood in The City',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`rains[i] > 0`: it rains on this lake, which becomes full; a full lake must not get rain again. `rains[i] == 0`: choose one lake to dry. Return an array with -1 for rainy days and the chosen lake for dry days, or an empty array if a flood cannot be avoided. Any valid answer is fine.

**Example**
```
[1,2,3,4]     → [-1,-1,-1,-1]
[1,2,0,0,2,1] → [-1,-1,2,1,-1,-1]
[1,2,0,1,2]   → []
```

**Constraints**
* `1 <= rains.length <= 10^5`
""",
    test=r"""
static AvoidFlood solution;

static void valid(const std::vector<int>& rains) {
    std::vector<int> out = solution.avoidFlood(rains);
    expectEqual(static_cast<int>(rains.size()), std::ssize(out));
    std::set<int> full;
    for (int i = 0; i < std::ssize(rains); ++i) {
        if (rains[i] > 0) {
            expectEqual(-1, out[i]);
            expectTrue(full.insert(rains[i]).second);
        } else {
            expectTrue(out[i] > 0);
            full.erase(out[i]);
        }
    }
}

TEST(examples) {
    valid({1, 2, 3, 4});
    valid({1, 2, 0, 0, 2, 1});
    valid({69, 0, 0, 0, 69});
    valid({1, 0, 2, 0, 2, 1});
    expectEqual({}, solution.avoidFlood({1, 2, 0, 1, 2}));
    expectEqual({}, solution.avoidFlood({0, 1, 1}));
}
""",
    versions=[
        dict(
            name='Scan for a dry day',
            idea='Search forward from the last rain for an unused dry day.',
            approach=r"""
**Without a sorted set.** The answer array marks used dry days. For each repeated lake, walk from its last rain to the first free one.

* Time: **O(n²)** — a scan per rainy day.
* Space: **O(n)** — the full lakes.
""",
            code=r"""
class AvoidFlood {
public:
    std::vector<int> avoidFlood(const std::vector<int>& rains) {
        std::vector<int> out(rains.size());
        MyHashMap<int, int> lastRain;
        for (int day = 0; day < std::ssize(rains); ++day) {
            int lake = rains[day];
            if (lake == 0) continue;
            out[day] = -1;
            std::optional<int> last = lastRain.get(lake);
            lastRain[lake] = day;
            if (!last) continue;
            int dry = *last;
            while (dry < day && out[dry] != 0) ++dry;
            if (dry == day) return {};
            out[dry] = lake;
        }
        std::replace(out.begin(), out.end(), 0, 1);
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(r) {
  const o = r.map(() => 0), l = {}; A.step('0 in the answer means: not decided yet.', A.arr('rains', r), A.arr('answer', o)); for (let i = 0; i < r.length; i++) { const x = r[i]; if (!x) { A.step(`Day ${i} is dry.`, A.arr('rains', r, { hl: { [i]: 'alt' } }), A.arr('answer', o)); continue; } o[i] = -1; const p = l[x]; l[x] = i; if (p === undefined) { A.step(`Lake ${x} gets full.`, A.arr('rains', r, { hl: { [i]: 'cur' } }), A.arr('answer', o)); continue; } let k = p; while (k < i && o[k] !== 0) k++; if (k === i) { A.step(`Lake ${x}: no free dry day between ${p} and ${i}.`, A.arr('rains', r, { range: [p, i], hl: { [i]: 'bad' } }), A.arr('answer', o)); A.step('A flood cannot be avoided.', A.text('Result', '[]', 'bad')); return; } o[k] = x; A.step(`Lake ${x}: walk from day ${p} to the first free dry day ${k}.`, A.arr('rains', r, { range: [p, k], hl: { [i]: 'cur' } }), A.arr('answer', o, { hl: { [k]: 'ok' } })); } A.step('No flood. Unused dry days get lake 1.', A.arr('Result', o.map(x => x || 1)));
}
A.scenario('Order of drying', '[1,2,0,0,2,1]', () => run([1, 2, 0, 0, 2, 1]));
""",
        ),
        dict(
            name='Sorted set of dry days',
            idea='When it rains on a full lake, use the first dry day after its last rain.',
            approach=r"""
**Decide late.** Keep the unused dry days in a sorted set. When a full lake gets rain again, it must have been dried after its last rain: take the earliest such day. Later days stay available, since they can serve more lakes. If there is none, a flood is certain. Unused dry days get any lake, for example 1.

* Time: **O(n log n)** — operations on the sorted set.
* Space: **O(n)** — full lakes and dry days.
""",
            code=r"""
class AvoidFlood {
public:
    std::vector<int> avoidFlood(const std::vector<int>& rains) {
        std::vector<int> out(rains.size());
        MyHashMap<int, int> lastRain;
        std::set<int> dryDays;
        for (int day = 0; day < std::ssize(rains); ++day) {
            int lake = rains[day];
            if (lake == 0) {
                dryDays.insert(day);
                out[day] = 1;
                continue;
            }
            out[day] = -1;
            if (std::optional<int> last = lastRain.get(lake)) {
                auto dry = dryDays.upper_bound(*last);  // the first dry day after the last rain
                if (dry == dryDays.end()) return {};
                out[*dry] = lake;
                dryDays.erase(dry);
            }
            lastRain[lake] = day;
        }
        return out;
    }
};
""",
            trace=r"""
function run(r) {
  const o = [], l = {}; let d = []; const V = h => [A.arr('rains', r, { hl: h }), A.arr('answer', o), A.map('last rain (full lakes)', l), A.arr('free dry days', d, { noIdx: true })]; A.step('A 0 is a dry day. Decide later which lake it dries.', V({})); for (let i = 0; i < r.length; i++) { const x = r[i]; if (!x) { d.push(i); o[i] = '?'; A.step(`Day ${i} is dry: keep it for later.`, V({ [i]: 'alt' })); continue; } o[i] = -1; if (l[x] === undefined) { l[x] = i; A.step(`Lake ${x} gets full.`, V({ [i]: 'cur' })); continue; } const k = d.find(y => y > l[x]); if (k === undefined) { A.step(`Lake ${x} is full since day ${l[x]}, and there is no free dry day after it.`, V({ [i]: 'bad', [l[x]]: 'sel' })); A.step('A flood cannot be avoided.', A.text('Result', '[]', 'bad')); return; } o[k] = x; d = d.filter(y => y !== k); const p = l[x]; l[x] = i; A.step(`Lake ${x} is full since day ${p}: dry it on day ${k}.`, V({ [i]: 'cur', [p]: 'sel', [k]: 'ok' })); } A.step('No flood. Unused dry days get lake 1.', A.arr('Result', o.map(x => (x === '?' ? 1 : x))));
}
A.scenario('Order of drying', '[1,2,0,0,2,1]', () => run([1, 2, 0, 0, 2, 1]));
A.scenario('Flood', '[1,2,0,1,2]', () => run([1, 2, 0, 1, 2]));
A.scenario('Dry day too early', '[0,1,2,0,2,0,1]', () => run([0, 1, 2, 0, 2, 0, 1]));
""",
        ),
    ],
)
