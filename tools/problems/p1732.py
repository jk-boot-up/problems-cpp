"""1732. Find the Highest Altitude"""

PROBLEM = dict(
    num=1732,
    slug='find-the-highest-altitude',
    title='Find the Highest Altitude',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
A biker starts at altitude 0; `gain[i]` is the change from point `i` to point `i + 1`. Return the highest altitude reached.

**Example**
```
[-5,1,5,0,-7] → 1,   [-4,-3,-2,-1,4,3,2] → 0
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static HighestAltitude solution;

TEST(examples) {
    expectEqual(1, solution.largestAltitude({-5, 1, 5, 0, -7}));
    expectEqual(0, solution.largestAltitude({-4, -3, -2, -1, 4, 3, 2}));
}
""",
    versions=[
        dict(
            name='Store all altitudes',
            idea='Compute the altitude of each point first, then search the largest one.',
            approach=r"""
**Two steps.** The altitudes are the prefix sums, starting with 0. Only the largest is needed, so the array could be avoided.

* Time: **O(n)** — two passes.
* Space: **O(n)** — all altitudes.
""",
            code=r"""
class HighestAltitude {
public:
    int largestAltitude(const std::vector<int>& gain) {
        std::vector<int> altitude(gain.size() + 1);
        for (int i = 0; i < std::ssize(gain); ++i) altitude[i + 1] = altitude[i] + gain[i];
        return *std::max_element(altitude.begin(), altitude.end());
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(g) {
  const H = [0]; A.step('The tour begins at altitude 0.', A.arr('gain', g), A.arr('altitude', H)); g.forEach((x, i) => { H.push(H[i] + x); A.step(`${H[i]} ${x < 0 ? '-' : '+'} ${Math.abs(x)} = ${H[i + 1]}.`, A.arr('gain', g, { hl: { [i]: 'cur' } }), A.arr('altitude', H, { hl: { [i + 1]: 'ok' } })); }); const m = Math.max(...H); A.step(`The largest value is ${m}.`, A.arr('altitude', H, { hl: { [H.indexOf(m)]: 'ok' } })); A.step(`${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Up and down', '[-5,1,5,0,-7]', () => run([-5, 1, 5, 0, -7]));
A.scenario('Never above the start', '[-4,-3,2,1]', () => run([-4, -3, 2, 1]));
""",
        ),
        dict(
            name='Running sum',
            idea='Altitudes are running sums of the gains; return the largest running sum (starting at 0).',
            approach=r"""
**Prefix sum.** Track the running altitude and its maximum, starting from 0.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two numbers.
""",
            code=r"""
class HighestAltitude {
public:
    int largestAltitude(const std::vector<int>& gain) {
        int altitude = 0, best = 0;
        for (int g : gain) {
            altitude += g;
            best = std::max(best, altitude);
        }
        return best;
    }
};
""",
            trace=r"""
function run(g) {
  const alt = [0];
  g.forEach((x, i) => { alt.push(alt[i] + x); A.step(`Gain ${x}: altitude ${alt[i + 1]}.`, A.arr('gain', g, { hl: { [i]: 'cur' } }), A.arr('altitude', alt, { hl: { [i + 1]: 'ok' } })); });
  A.step(`Highest altitude: ${Math.max(...alt)}.`, A.arr('altitude', alt, { hl: { [alt.indexOf(Math.max(...alt))]: 'ok' } }), A.text('Result', Math.max(...alt), 'ok'));
}
A.scenario('Classic', 'gain = [-5,1,5,0,-7]', () => run([-5, 1, 5, 0, -7]));
""",
        ),
    ],
)
