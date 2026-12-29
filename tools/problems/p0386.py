"""386. Lexicographical Numbers"""

PROBLEM = dict(
    num=386,
    slug='lexicographical-numbers',
    title='Lexicographical Numbers',
    diff='Medium',
    topic='Trie',
    spec=r"""
Return the numbers `1..n` sorted in **lexicographical** (dictionary) order, in O(n) time and O(1) extra space.

**Example**
```
n = 13 → [1,10,11,12,13,2,3,4,5,6,7,8,9]
n = 2  → [1,2]
```

**Constraints**
* `1 <= n <= 5 * 10^4`
""",
    test=r"""
static LexicographicalNumbers solution;

TEST(examples) {
    expectEqual({1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9}, solution.lexicalOrder(13));
    expectEqual({1, 2}, solution.lexicalOrder(2));
    expectEqual({1}, solution.lexicalOrder(1));
}

TEST(matchesStringSort) {
    for (int n : std::vector<int>{9, 10, 99, 100, 101, 1234, 50000}) {
        std::vector<std::string> s;
        for (int i = 1; i <= n; ++i) s.push_back(std::to_string(i));
        std::sort(s.begin(), s.end());
        std::vector<int> expected;
        for (const std::string& x : s) expected.push_back(std::stoi(x));
        expectEqual(expected, solution.lexicalOrder(n));
    }
}
""",
    versions=[
        dict(
            name='Sort as texts',
            idea='Convert the numbers to texts and sort them.',
            approach=r"""
**Library sort.** The order of the texts is exactly the wanted order. The sort does not use that the numbers form a regular pattern.

* Time: **O(n log n · log n)** — `n log n` comparisons of up to `log n` digits.
* Space: **O(n)** — the texts.
""",
            code=r"""
class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<std::string> texts(n);
        for (int i = 0; i < n; ++i) texts[i] = std::to_string(i + 1);
        std::sort(texts.begin(), texts.end());
        std::vector<int> out;
        for (const std::string& text : texts) out.push_back(std::stoi(text));
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(n) {
  const T = [...Array(n).keys()].map(i => String(i + 1)); A.step('Write the numbers as texts.', A.arr('texts', T, { noIdx: true })); for (const m of [1, 2]) { T.sort((a, b) => a.slice(0, m) < b.slice(0, m) ? -1 : a.slice(0, m) > b.slice(0, m) ? 1 : 0); A.step(m === 1 ? 'The first letter decides first.' : 'For equal first letters, the shorter text or the second letter decides.', A.arr('texts', T, { noIdx: true, hl: Object.fromEntries(T.map((t, i) => [i, t.length > 1 ? 'alt' : 'ok'])) })); } A.step('Convert them back.', A.arr('Result', T.map(Number), { noIdx: true }));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
A.scenario('Up to 21', 'n = 21', () => run(21));
""",
        ),
        dict(
            name='Recursion over the digits',
            idea='Append each digit to a number and visit the longer numbers first.',
            approach=r"""
**Depth-first search.** The numbers form a tree: the children of 1 are 10 to 19. Its preorder is the wanted order. A number above `n` ends the branch, because all following ones are larger, too.

* Time: **O(n)** — one call per number and a few that fail.
* Space: **O(log n)** — recursion depth, one level per digit.
""",
            code=r"""
class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<int> out;
        for (int first = 1; first <= 9; ++first) visit(first, n, out);
        return out;
    }

private:
    void visit(int x, int n, std::vector<int>& out) {
        if (x > n) return;
        out.push_back(x);
        for (int digit = 0; digit <= 9; ++digit) visit(10 * x + digit, n, out);
    }
};
""",
            tc='n',
            sc='logn',
            trace=r"""
function run(n) {
  const O = [], S = []; A.step(`All numbers up to ${n}, ordered like words.`, A.vars({ n })); const f = x => { if (x > n) return; O.push(x); S.push(x); A.step(10 * x <= n ? `Write ${x}, then the numbers that begin with ${x}.` : `Write ${x}; ${10 * x} is too large.`, A.arr('output', O, { noIdx: true, hl: { [O.length - 1]: 'ok' } }), A.stack('open calls', S)); for (let d = 0; d < 10; d++) f(10 * x + d); S.pop(); }; for (let i = 1; i < 10; i++) f(i); A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Up to 13', 'n = 13', () => run(13));
A.scenario('Up to 21', 'n = 21', () => run(21));
""",
        ),
        dict(
            name='Iterative pre-order walk',
            idea='Walk the implicit 10-ary trie in pre-order: go deeper by ×10, otherwise step to the next sibling.',
            approach=r"""
**Pre-order of a digit trie.** After `cur`, the next number in dictionary order is `cur * 10` if that is `<= n` (go to the first child).
Otherwise go to the next sibling `cur + 1`; but first climb up (`cur /= 10`) while `cur` ends in 9 or `cur + 1 > n`, since those have no
next sibling at this level.

* Time: **O(n)** — each step moves along the trie a bounded amortised amount.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<int> out;
        int cur = 1;
        for (int i = 0; i < n; ++i) {
            out.push_back(cur);
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                ++cur;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(n) {
  const out = []; let cur = 1;
  A.step(`Visit 1..${n} as a dictionary would. Think of a tree where the children of x are x0..x9.`, A.vars({ n }));
  for (let i = 0; i < n; i++) {
    out.push(cur);
    let say;
    if (cur * 10 <= n) { say = `${cur}: its first child ${cur * 10} exists, so go down.`; cur *= 10; }
    else { const from = cur; while (cur % 10 === 9 || cur + 1 > n) cur = Math.floor(cur / 10); cur++; say = `${from}: no child ≤ ${n}. ${from !== cur - 1 ? `Climb up to ${cur - 1}, then` : 'Step'} to the next sibling ${cur}.`; }
    A.step(say, A.arr('order', out, { hl: { [out.length - 1]: 'ok' } }), A.vars({ next: i < n - 1 ? cur : '—' }));
  }
  A.step(`All ${n} numbers in dictionary order.`, A.arr('order', out));
}
A.scenario('n = 13', 'n = 13', () => run(13));
A.scenario('n = 21', 'climbs after 19', () => run(21));
""",
        ),
    ],
)
