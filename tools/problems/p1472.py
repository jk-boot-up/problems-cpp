"""1472. Design Browser History"""

PROBLEM = dict(
    num=1472,
    slug='design-browser-history',
    title='Design Browser History',
    diff='Medium',
    topic='Design',
    spec=r"""
A browser starts on `homepage`. `visit(url)` opens a page and clears the forward history. `back(steps)` and `forward(steps)` move as far as possible up to `steps` and return the current page.

**Example**
```
visit google, facebook, youtube; back(1) → facebook, back(1) → google
forward(1) → facebook; visit linkedin; forward(2) → linkedin
back(2) → google, back(7) → leetcode
```

**Constraints**
* up to `5000` calls, `1 <= steps <= 100`
""",
    test=r"""
TEST(examples) {
    BrowserHistory b("leetcode.com");
    b.visit("google.com");
    b.visit("facebook.com");
    b.visit("youtube.com");
    expectEqual("facebook.com", b.back(1));
    expectEqual("google.com", b.back(1));
    expectEqual("facebook.com", b.forward(1));
    b.visit("linkedin.com");
    expectEqual("linkedin.com", b.forward(2));
    expectEqual("google.com", b.back(2));
    expectEqual("leetcode.com", b.back(7));
}
""",
    versions=[
        dict(
            name='Two stacks',
            idea='Pages behind and pages ahead are two stacks; steps move pages between them.',
            approach=r"""
**Move page by page.** `back` pushes the current page on the forward stack and pops the previous one; `forward` does the reverse. `visit` clears the forward stack.

* Time: **O(steps)** — per move; clearing is paid for by earlier visits.
* Space: **O(n)** — both stacks.
""",
            code=r"""
class BrowserHistory {
    std::stack<std::string> behind;
    std::deque<std::string> ahead;
    std::string current;

public:
    explicit BrowserHistory(const std::string& homepage) { current = homepage; }

    void visit(const std::string& url) {
        behind.push(current);
        current = url;
        ahead.clear();
    }

    std::string back(int steps) {
        for (; steps > 0 && !behind.empty(); --steps) {
            ahead.push_front(current);
            current = std::move(behind.top());
            behind.pop();
        }
        return current;
    }

    std::string forward(int steps) {
        for (; steps > 0 && !ahead.empty(); --steps) {
            behind.push(current);
            current = std::move(ahead.front());
            ahead.pop_front();
        }
        return current;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(home, ops) {
  const b = [], f = []; let c = home; const V = () => [A.arr('behind (top on the right)', b, { noIdx: true }), A.text('current', c, 'ok'), A.arr('ahead (top on the left)', f, { noIdx: true })]; A.step('Two stacks around the current page.', V()); for (const [o, x] of ops) { if (o === 'visit') { b.push(c); c = x; f.length = 0; A.step(`visit ${x}: the old page goes behind, the pages ahead are cleared.`, V()); } else { let n = 0; for (; n < x && (o === 'back' ? b : f).length; n++) { if (o === 'back') { f.unshift(c); c = b.pop(); } else { b.push(c); c = f.shift(); } } A.step(`${o}(${x}): moved ${n} page${n === 1 ? '' : 's'}.`, V()); } }
}
A.scenario('LeetCode example', '10 calls', () => run('leetcode', [['visit', 'google'], ['visit', 'facebook'], ['visit', 'youtube'], ['back', 1], ['back', 1], ['forward', 1], ['visit', 'linkedin'], ['forward', 2], ['back', 2], ['back', 7]]));
""",
        ),
        dict(
            name='Array with two bounds',
            idea='Keep the pages in a list; visiting overwrites the next slot and cuts off everything after it.',
            approach=r"""
**An index and an end.** `at` is the current page and `last` the final valid one. Moving is arithmetic with a limit. A visit writes to `at + 1` and sets `last` there, so older pages behind it are simply ignored.

* Time: **O(1)** — per call.
* Space: **O(n)** — the visited pages.
""",
            code=r"""
class BrowserHistory {
    std::vector<std::string> pages;
    int at = 0;
    int last = 0;

public:
    explicit BrowserHistory(const std::string& homepage) { pages.push_back(homepage); }

    void visit(const std::string& url) {
        last = ++at;
        if (at < std::ssize(pages)) pages[at] = url;
        else pages.push_back(url);
    }

    std::string back(int steps) {
        at = std::max(0, at - steps);
        return pages[at];
    }

    std::string forward(int steps) {
        at = std::min(last, at + steps);
        return pages[at];
    }
};
""",
            trace=r"""
function run(home, ops) {
  const p = [home]; let a = 0, l = 0; const V = c => A.arr('pages', p, { range: [0, l], hl: { ...Object.fromEntries(p.map((_, i) => [i, i > l ? 'bad' : ''])), [a]: c } }); A.step(`Start on ${home}.`, V('ok')); for (const [o, x] of ops) { if (o === 'visit') { l = ++a; p[a] = x; A.step(`visit ${x}: write it at ${a}; nothing after it is valid.`, V('ok')); } else { a = o === 'back' ? Math.max(0, a - x) : Math.min(l, a + x); A.step(`${o}(${x}): now on ${p[a]}.`, V('cur')); } }
}
A.scenario('LeetCode example', '10 calls', () => run('leetcode', [['visit', 'google'], ['visit', 'facebook'], ['visit', 'youtube'], ['back', 1], ['back', 1], ['forward', 1], ['visit', 'linkedin'], ['forward', 2], ['back', 2], ['back', 7]]));
A.scenario('Old pages are cut off', 'visit after going back', () => run('home', [['visit', 'a'], ['visit', 'b'], ['visit', 'c'], ['back', 3], ['visit', 'd'], ['forward', 5]]));
""",
        ),
    ],
)
