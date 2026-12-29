"""3020. Find the Maximum Number of Elements in Subset"""

PROBLEM = dict(
    num=3020,
    slug='find-the-maximum-number-of-elements-in-subset',
    title='Find the Maximum Number of Elements in Subset',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Choose a subset that can be arranged as `x, x², x⁴, …, x^k, …, x⁴, x², x`: the middle occurs once, all others twice. Return its largest size.

**Example**
```
[5,4,1,2,2] → 3   (2, 4, 2)
[1,3,2,4]   → 1
```

**Constraints**
* `2 <= n <= 10^5`, numbers up to `10^9`
""",
    test=r"""
static SquarePattern solution;

TEST(examples) {
    expectEqual(3, solution.maximumLength({5, 4, 1, 2, 2}));
    expectEqual(1, solution.maximumLength({1, 3, 2, 4}));
    expectEqual(5, solution.maximumLength({1, 1, 1, 1, 1, 1}));
    expectEqual(5, solution.maximumLength({2, 2, 4, 4, 16, 16}));
    expectEqual(1, solution.maximumLength({1000000000, 1000000000}));
}
""",
    versions=[
        dict(
            name='Count by scanning',
            idea='The same steps, but count the copies with a loop.',
            approach=r"""
**Without a map.** Each question "how many x are there?" goes through the whole array.

* Time: **O(n²)** — at most five scans for each number.
* Space: **O(1)**
""",
            code=r"""
class SquarePattern {
public:
    int maximumLength(const std::vector<int>& nums) {
        int best = 0;
        for (int start : nums) {
            if (start == 1) {
                int ones = count(nums, 1);
                best = std::max(best, ones % 2 == 1 ? ones : ones - 1);
                continue;
            }
            int length = 0, copies;
            long long x = start;
            for (; (copies = count(nums, x)) >= 2; x *= x) length += 2;
            best = std::max(best, copies == 1 ? length + 1 : length - 1);
        }
        return best;
    }

private:
    int count(const std::vector<int>& nums, long long x) {
        int copies = 0;
        for (int y : nums)
            if (x == y) ++copies;
        return copies;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0, w = 0; const c = x => { w += a.length; return a.filter(y => y === x).length; }; A.step('Try each number as the start.', A.arr('nums', a)); a.forEach((s, i) => { if (s === 1) { const o = c(1), u = o % 2 ? o : o - 1; b = Math.max(b, u); A.step(`${o} one${o > 1 ? 's' : ''}: ${u} usable.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((y, j) => [j, y === 1 ? 'ok' : ''])) }), A.vars({ best: b, 'compared numbers': w })); return; } let x = s, l = 0, k; const S = new Set(); while ((k = c(x)) >= 2) { S.add(x); l += 2; x *= x; } if (k) S.add(x); const u = k ? l + 1 : l - 1; b = Math.max(b, u); A.step(`Start ${s}: size ${u}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((y, j) => [j, S.has(y) ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ best: b, 'compared numbers': w })); }); A.step(`Largest size ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One square', '[5,4,1,2,2]', () => run([5, 4, 1, 2, 2]));
""",
        ),
        dict(
            name='Follow the squares',
            idea='Begin with each number and go from square to square as long as there are two of each.',
            approach=r"""
**Counts.** Starting from `x`, two copies are needed to go on to `x²`. Squares grow so fast that at most five steps are possible. At the end, one copy is enough for the middle; if there is none, the last pair gives back one. The number 1 is its own square: take an odd number of ones.

* Time: **O(n)** — at most five steps for each different number.
* Space: **O(n)** — the map.
""",
            code=r"""
class SquarePattern {
public:
    int maximumLength(const std::vector<int>& nums) {
        MyHashMap<long long, int> count;
        for (int x : nums) ++count[static_cast<long long>(x)];
        int ones = count.getOrDefault(1LL, 0), best = ones % 2 == 1 ? ones : ones - 1;
        for (long long start : count.keys()) {
            if (start == 1) continue;
            int length = 0;
            long long x = start;
            for (; count.getOrDefault(x, 0) >= 2; x *= x) length += 2;
            best = std::max(best, count.contains(x) ? length + 1 : length - 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); const o = C[1] || 0; let b = o % 2 ? o : Math.max(0, o - 1); A.step('Count the numbers.', A.arr('nums', a), A.map('count', C)); A.step(o ? `Ones: ${o}, usable ${b}.` : 'There are no ones.', A.map('count', C, { hl: 1 }), A.vars({ best: b })); for (const s of Object.keys(C).map(Number)) { if (s === 1) continue; let x = s, l = 0; const P = []; while ((C[x] || 0) >= 2) { P.push(x); l += 2; x *= x; } const m = C[x] > 0; const S = m ? [...P, x, ...P.slice().reverse()] : [...P, ...P.slice(0, -1).reverse()]; b = Math.max(b, S.length); A.step(`Start ${s}: ${P.length ? `pairs of ${P.join(', ')}; ` : ''}${m ? `${x} is the middle` : `there is no ${x}, so ${P.at(-1)} is the middle`}.`, A.map('count', C, { hl: s }), A.arr('pattern', S, { noIdx: true, hl: { [S.length >> 1]: 'ok' } }), A.vars({ best: b })); } A.step(`Largest size ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One square', '[5,4,1,2,2]', () => run([5, 4, 1, 2, 2]));
A.scenario('Last pair gives the middle', '[2,2,4,4,16,16,1,1]', () => run([2, 2, 4, 4, 16, 16, 1, 1]));
""",
        ),
    ],
)
