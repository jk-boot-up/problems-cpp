"""2086. Minimum Number of Food Buckets to Feed the Hamsters"""

PROBLEM = dict(
    num=2086,
    slug='minimum-number-of-food-buckets-to-feed-the-hamsters',
    title='Minimum Number of Food Buckets to Feed the Hamsters',
    diff='Medium',
    topic='Greedy',
    spec=r"""
In a row, `H` is a hamster and `.` an empty place where a food bucket may stand. A hamster is fed if a bucket stands directly next to it. Return the fewest buckets that feed all, or -1.

**Example**
```
"H..H"  → 2
".H.H." → 1
".HHH." → -1
```

**Constraints**
* `1 <= hamsters.length <= 10^5`
""",
    test=r"""
static HamsterFoodBuckets solution;

TEST(examples) {
    expectEqual(2, solution.minimumBuckets("H..H"));
    expectEqual(1, solution.minimumBuckets(".H.H."));
    expectEqual(-1, solution.minimumBuckets(".HHH."));
    expectEqual(-1, solution.minimumBuckets("H"));
    expectEqual(0, solution.minimumBuckets("..."));
    expectEqual(3, solution.minimumBuckets(".HH.H.H.H.."));
}
""",
    versions=[
        dict(
            name='Count patterns',
            idea='Two hamsters around one gap share a bucket; every other hamster needs its own.',
            approach=r"""
**String replacement.** Every bucket feeds one hamster or, in the pattern `H.H`, two. Replacing `H.H` from left to right finds the most disjoint pairs. The impossible cases are `HHH`, `HH` at a border, and a lone `H`.

* Time: **O(n)** — a few passes.
* Space: **O(n)** — the changed string.
""",
            code=r"""
class HamsterFoodBuckets {
public:
    int minimumBuckets(const std::string& hamsters) {
        std::string s = std::string("H") + hamsters + "H";  // a border is like a hamster
        if (s.find("HHH") != std::string::npos) return -1;
        std::string shared = replaceAll(hamsters, "H.H", "B");
        int buckets = 0;
        for (char c : shared)
            if (c != '.') ++buckets;
        return buckets;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const e = 'H' + s + 'H'; A.step('Treat both borders like hamsters.', A.chars('with borders', e)); const k = e.indexOf('HHH'); A.step(k >= 0 ? 'HHH: the middle one has no free place.' : 'There is no HHH, so every hamster has a free place.', A.chars('with borders', e, { hl: k >= 0 ? { [k]: 'bad', [k + 1]: 'bad', [k + 2]: 'bad' } : {} })); if (k >= 0) { A.step('Impossible.', A.text('Result', -1, 'bad')); return; } const t = s.replaceAll('H.H', 'B'); const hl = {}; for (let i = 0; i < s.length; i++) if (s.startsWith('H.H', i)) { hl[i] = hl[i + 1] = hl[i + 2] = 'ok'; i += 2; } A.step('Every H.H needs only one bucket.', A.chars('row', s, { hl })); const n = [...t].filter(c => c !== '.').length; A.step('Replace these patterns by B. Each B and each H left costs one bucket.', A.chars('replaced', t, { hl: Object.fromEntries([...t].map((c, i) => [i, c === 'B' ? 'ok' : c === 'H' ? 'cur' : ''])) })); A.step(`${n} buckets.`, A.text('Result', n, 'ok'));
}
A.scenario('Sharing buckets', '".H.H..HH."', () => run('.H.H..HH.'));
""",
        ),
        dict(
            name='Prefer the bucket on the right',
            idea='From left to right, a hungry hamster gets its bucket on the right, where the next one can share it.',
            approach=r"""
**Share with the next hamster.** A bucket to the right of a hamster at `i` also feeds a hamster at `i + 2`, so after placing it, those three places are done. If the right side is not empty, the left side must be used; if that is not empty either, it is impossible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class HamsterFoodBuckets {
public:
    int minimumBuckets(const std::string& hamsters) {
        int buckets = 0, n = std::ssize(hamsters);
        for (int i = 0; i < n; ++i) {
            if (hamsters[i] == '.') continue;
            if (i + 1 < n && hamsters[i + 1] == '.') i += 2;  // also feeds a hamster at i + 2
            else if (i == 0 || hamsters[i - 1] == 'H') return -1;
            ++buckets;
        }
        return buckets;
    }
};
""",
            trace=r"""
function run(s) {
  const r = [...s]; let n = 0; A.step('Go from left to right. B marks a bucket.', A.chars('row', r)); for (let i = 0; i < s.length; i++) { if (s[i] === '.') continue; if (r[i - 1] === 'B') { A.step(`The hamster at ${i} shares the bucket at ${i - 1}.`, A.chars('row', r, { hl: { [i]: 'ok', [i - 1]: 'ok' } }), A.vars({ buckets: n })); continue; } if (s[i + 1] === '.') { r[i + 1] = 'B'; n++; A.step(`Hamster at ${i}: put a bucket on its right.`, A.chars('row', r, { hl: { [i]: 'ok', [i + 1]: 'cur' } }), A.vars({ buckets: n })); } else if (s[i - 1] === '.') { r[i - 1] = 'B'; n++; A.step(`Hamster at ${i}: the right side is not free, use the left.`, A.chars('row', r, { hl: { [i]: 'ok', [i - 1]: 'cur' } }), A.vars({ buckets: n })); } else { A.step(`The hamster at ${i} has no free place beside it.`, A.chars('row', r, { hl: { [i]: 'bad' } })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } } A.step(`${n} buckets.`, A.text('Result', n, 'ok'));
}
A.scenario('Sharing buckets', '".H.H..HH."', () => run('.H.H..HH.'));
A.scenario('Hamster without a free place', '".H.HHH."', () => run('.H.HHH.'));
""",
        ),
    ],
)
