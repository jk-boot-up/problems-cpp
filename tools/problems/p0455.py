"""455. Assign Cookies"""

PROBLEM = dict(
    num=455,
    slug='assign-cookies',
    title='Assign Cookies',
    diff='Easy',
    topic='Greedy',
    spec=r"""
Child `i` is content with a cookie of size at least `g[i]`. Cookie `j` has size `s[j]`. Each child gets at most one cookie. Return the
maximum number of content children.

**Example**
```
g = [1,2,3], s = [1,1]   → 1
g = [1,2],   s = [1,2,3] → 2
```

**Constraints**
* `1 <= g.length <= 3 * 10^4`, `0 <= s.length <= 3 * 10^4`
""",
    test=r"""
static AssignCookies solution;

TEST(examples) {
    expectEqual(1, solution.findContentChildren({1, 2, 3}, {1, 1}));
    expectEqual(2, solution.findContentChildren({1, 2}, {1, 2, 3}));
    expectEqual(0, solution.findContentChildren({1}, {}));
    expectEqual(2, solution.findContentChildren({10, 9, 8, 7}, {5, 6, 7, 8}));
}
""",
    versions=[
        dict(
            name='Smallest fitting cookie by search',
            idea='Search for each child the smallest free cookie that is large enough.',
            approach=r"""
**Greedy without sorting.** The order of the children does not matter here. A child takes a cookie that is much too large only if all closer ones are gone already, so another assignment could not serve more children.

* Time: **O(n · m)** — a search over all cookies per child.
* Space: **O(m)** — marks for used cookies.
""",
            code=r"""
class AssignCookies {
public:
    int findContentChildren(const std::vector<int>& g, const std::vector<int>& s) {
        std::vector<bool> used(s.size());
        int content = 0;
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < std::ssize(s); ++j)
                if (!used[j] && s[j] >= greed && (best < 0 || s[j] < s[best])) best = j;
            if (best < 0) continue;
            used[best] = true;
            ++content;
        }
        return content;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(g, s) {
  const U = {}; let c = 0; A.step('Give each child the smallest cookie that is enough.', A.arr('greed', g), A.arr('cookies', s)); g.forEach((x, i) => { let b = -1; s.forEach((y, j) => { if (!U[j] && y >= x && (b < 0 || y < s[b])) b = j; }); if (b >= 0) c++; A.step(b < 0 ? `Greed ${x}: no free cookie is large enough.` : `Greed ${x}: take the cookie of size ${s[b]}.`, A.arr('greed', g, { hl: { [i]: b < 0 ? 'bad' : 'ok' } }), A.arr('cookies', s, { hl: { ...U, ...(b < 0 ? {} : { [b]: 'ok' }) } }), A.vars({ content: c })); if (b >= 0) U[b] = 'sel'; }); A.step(`${c} content child${c === 1 ? '' : 'ren'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Not enough cookies', '[1,2,3] and [1,1]', () => run([1, 2, 3], [1, 1]));
A.scenario('Large cookie is kept', '[7,10,8] and [9,12,5]', () => run([7, 10, 8], [9, 12, 5]));
""",
        ),
        dict(
            name='Sort and two pointers',
            idea='Sort both; give each cookie, smallest first, to the least greedy child it can satisfy.',
            approach=r"""
**Greedy.** Sort both arrays. Walk the cookies from smallest; if the current cookie satisfies the least greedy unsatisfied child, give it
and move to the next child. A cookie too small for that child is too small for everyone left, so skip it.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class AssignCookies {
public:
    int findContentChildren(const std::vector<int>& g, const std::vector<int>& s) {
        std::vector<int> greed = g;
        std::vector<int> size = s;
        std::sort(greed.begin(), greed.end());
        std::sort(size.begin(), size.end());
        int child = 0;
        for (int j = 0; j < std::ssize(size) && child < std::ssize(greed); ++j)
            if (size[j] >= greed[child]) ++child;
        return child;
    }
};
""",
            trace=r"""
function run(g, s) {
  const G = g.slice().sort((a, b) => a - b), S = s.slice().sort((a, b) => a - b), hlG = {}, hlS = {}; let child = 0;
  A.step('Sort children by greed and cookies by size.', A.arr('greed', G), A.arr('cookies', S));
  for (let j = 0; j < S.length && child < G.length; j++) {
    if (S[j] >= G[child]) { hlG[child] = 'ok'; hlS[j] = 'ok'; A.step(`Cookie ${S[j]} ≥ greed ${G[child]}: that child is content.`, A.arr('greed', G, { hl: hlG }), A.arr('cookies', S, { hl: hlS }), A.vars({ content: child + 1 })); child++; }
    else { hlS[j] = 'bad'; A.step(`Cookie ${S[j]} < greed ${G[child]}: too small for anyone left. Skip it.`, A.arr('greed', G, { hl: { ...hlG, [child]: 'cur' } }), A.arr('cookies', S, { hl: hlS }), A.vars({ content: child })); }
  }
  A.step(`${child} content child${child === 1 ? '' : 'ren'}.`, A.text('Result', child, 'ok'));
}
A.scenario('Not enough', 'g = [1,2,3], s = [1,1]', () => run([1, 2, 3], [1, 1]));
A.scenario('Skip small cookies', 'g = [10,9,8,7], s = [5,6,7,8]', () => run([10, 9, 8, 7], [5, 6, 7, 8]));
""",
        ),
    ],
)
