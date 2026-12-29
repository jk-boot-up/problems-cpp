"""1431. Kids With the Greatest Number of Candies"""

PROBLEM = dict(
    num=1431,
    slug='kids-with-the-greatest-number-of-candies',
    title='Kids With the Greatest Number of Candies',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
For each kid, return whether giving them all `extraCandies` would make their count at least the largest count among all kids.

**Example**
```
candies = [2,3,5,1,3], extraCandies = 3 → [true,true,true,false,true]
```

**Constraints**
* `2 <= n <= 100`
""",
    test=r"""
static KidsWithCandies solution;

TEST(examples) {
    expectEqual({true, true, true, false, true}, solution.kidsWithCandies({2, 3, 5, 1, 3}, 3));
    expectEqual({true, false, false, false, false}, solution.kidsWithCandies({4, 2, 1, 1, 2}, 1));
}
""",
    versions=[
        dict(
            name='Compare with every other kid',
            idea='Give the extra candies to one kid and compare with all.',
            approach=r"""
**Brute force.** The kid has the greatest number if nobody has more. Searching the maximum once would replace all these comparisons.

* Time: **O(n²)** — `n` comparisons per kid.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class KidsWithCandies {
public:
    std::vector<bool> kidsWithCandies(const std::vector<int>& candies, int extraCandies) {
        std::vector<bool> out;
        for (int own : candies) {
            bool greatest = true;
            for (int other : candies)
                if (other > own + extraCandies) greatest = false;
            out.push_back(greatest);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, e) {
  const O = []; A.step(`Each kid gets ${e} extra candies in turn.`, A.arr('candies', a)); a.forEach((x, i) => { const B = a.map((_, j) => j).filter(j => a[j] > x + e); O.push(!B.length); A.step(`${x} + ${e} = ${x + e}: ${B.length ? `${B.length} kid${B.length > 1 ? 's have' : ' has'} more` : 'nobody has more'}.`, A.arr('candies', a, { hl: { ...Object.fromEntries(B.map(j => [j, 'bad'])), [i]: B.length ? 'cur' : 'ok' } }), A.arr('result', O)); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('One kid stays behind', '[2,3,5,1,3], 3 extra', () => run([2, 3, 5, 1, 3], 3));
A.scenario('Only one kid', '[4,2,1,1,2], 1 extra', () => run([4, 2, 1, 1, 2], 1));
""",
        ),
        dict(
            name='Compare with the maximum',
            idea='A kid can become (tied) greatest exactly when candies + extra reaches the current maximum.',
            approach=r"""
**One maximum.** Compute `max`; kid `i` qualifies iff `candies[i] + extra >= max`.

* Time: **O(n)** — two passes.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class KidsWithCandies {
public:
    std::vector<bool> kidsWithCandies(const std::vector<int>& candies, int extraCandies) {
        int max = 0;
        for (int c : candies) max = std::max(max, c);
        std::vector<bool> out;
        for (int c : candies) out.push_back(c + extraCandies >= max);
        return out;
    }
};
""",
            trace=r"""
function run(c, extra) {
  const max = Math.max(...c);
  A.step(`The most candies any kid has is ${max}.`, A.arr('candies', c, { hl: { [c.indexOf(max)]: 'alt' } }));
  const out = c.map(x => x + extra >= max);
  c.forEach((x, i) => A.step(`Kid ${i}: ${x} + ${extra} = ${x + extra} ${x + extra >= max ? '≥' : '<'} ${max}.`, A.arr('candies', c, { hl: { [i]: out[i] ? 'ok' : 'bad' } }), A.arr('result', out.slice(0, i + 1).map(String))));
}
A.scenario('Classic', 'candies = [2,3,5,1,3], extra = 3', () => run([2, 3, 5, 1, 3], 3));
""",
        ),
    ],
)
