"""870. Advantage Shuffle"""

PROBLEM = dict(
    num=870,
    slug='advantage-shuffle',
    title='Advantage Shuffle',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Rearrange `nums1` so that as many indices as possible have `nums1[i] > nums2[i]`. Return any best arrangement.

**Example**
```
[2,7,11,15], [1,10,4,11]   → [2,11,7,15]
[12,24,8,32], [13,25,32,11] → [24,32,8,12]
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static AdvantageShuffle solution;

static void check(int wins, const std::vector<int>& a, const std::vector<int>& b) {
    std::vector<int> r = solution.advantageCount(a, b);
    int count = 0;
    for (int i = 0; i < std::ssize(b); ++i)
        if (r[i] > b[i]) ++count;
    expectEqual(wins, count);
    std::vector<int> x = a;
    std::vector<int> y = r;
    std::sort(x.begin(), x.end());
    std::sort(y.begin(), y.end());
    expectEqual(x, y);
}

TEST(examples) {
    check(4, {2, 7, 11, 15}, {1, 10, 4, 11});
    check(3, {12, 24, 8, 32}, {13, 25, 32, 11});
    check(0, {1, 1}, {1, 1});
    check(2, {2, 0, 4, 1, 2}, {9, 3, 0, 9, 9});
}
""",
    versions=[
        dict(
            name='Smallest winner from a sorted multiset',
            idea='For each opponent, take the smallest of our numbers that is larger.',
            approach=r"""
**A sorted multiset.** `upper_bound` on a `std::multiset` finds the cheapest winner; if there is none, use the smallest number, which is the least useful for others. The opponents can be handled in any order.

* Time: **O(n log n)** — tree operations per element.
* Space: **O(n)** — the multiset.
""",
            code=r"""
class AdvantageShuffle {
public:
    std::vector<int> advantageCount(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::multiset<int> own(nums1.begin(), nums1.end());
        std::vector<int> out;
        for (int rival : nums2) {
            auto x = own.upper_bound(rival);      // the smallest value that beats the rival
            if (x == own.end()) x = own.begin();  // nothing does: give up the smallest one
            out.push_back(*x);
            own.erase(x);
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, b) {
  const s = a.slice().sort((x, y) => x - y), R = b.map(() => ''); let w = 0; A.step('Our numbers, sorted.', A.arr('own', s, { noIdx: true }), A.arr('nums2', b)); b.forEach((y, i) => { const k = s.findIndex(x => x > y), o = k >= 0, j = o ? k : 0, x = s[j]; if (o) w++; A.step(o ? `The smallest number above ${y} is ${x}.` : `Nothing beats ${y}: use the smallest number ${x}.`, A.arr('own', s, { noIdx: true, hl: { [j]: o ? 'ok' : 'bad' } }), A.arr('nums2', b, { hl: { [i]: 'cur' } }), A.vars({ wins: w })); s.splice(j, 1); R[i] = x; }); A.step(`${w} advantages.`, A.arr('Result', R));
}
A.scenario('One is sacrificed', '4 numbers', () => run([12, 24, 8, 32], [13, 25, 32, 11]));
""",
        ),
        dict(
            name='Strongest against strongest',
            idea='Serve the largest opponents first: beat them with the largest number, or sacrifice the smallest.',
            approach=r"""
**Two pointers on the sorted numbers.** If our largest number beats the largest opponent, use it there. If it does not, nobody can beat this opponent, so give the smallest number away. Sort the indices of `nums2` to know where each number belongs.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — sorted copy and indices.
""",
            code=r"""
class AdvantageShuffle {
public:
    std::vector<int> advantageCount(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int n = std::ssize(nums1), small = 0, large = n - 1;
        std::vector<int> own = nums1;
        std::vector<int> out(n);
        std::sort(own.begin(), own.end());
        std::vector<int> order(n);
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums2[a] < nums2[b]; });
        for (int k = n - 1; k >= 0; --k) {
            int i = order[k];
            out[i] = own[large] > nums2[i] ? own[large--] : own[small++];
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  const s = a.slice().sort((x, y) => x - y), n = a.length, O = b.map((_, i) => i).sort((x, y) => b[y] - b[x]), R = b.map(() => ''); let l = 0, h = n - 1, w = 0; const V = (i, o) => [A.arr('own, sorted', s, { range: [l, h] }), A.arr('nums2', b, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('result', R, { hl: { [i]: o ? 'ok' : 'bad' } })]; A.step('Sort our own numbers.', A.arr('own, sorted', s), A.arr('nums2', b)); for (const i of O) { const o = s[h] > b[i], x = o ? s[h--] : s[l++]; if (o) w++; R[i] = x; A.step(o ? `${x} beats the largest remaining opponent ${b[i]}.` : `Nobody beats ${b[i]}: give away the smallest number ${x}.`, V(i, o), A.vars({ wins: w })); } A.step(`${w} advantages.`, A.arr('Result', R));
}
A.scenario('One is sacrificed', '4 numbers', () => run([12, 24, 8, 32], [13, 25, 32, 11]));
A.scenario('All win', '4 numbers', () => run([2, 7, 11, 15], [1, 10, 4, 11]));
""",
        ),
    ],
)
