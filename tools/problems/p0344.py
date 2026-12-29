"""344. Reverse String"""

PROBLEM = dict(
    num=344,
    slug='reverse-string',
    title='Reverse String',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Reverse an array of characters `s` **in place** with O(1) extra memory.

**Example**
```
["h","e","l","l","o"] → ["o","l","l","e","h"]
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static ReverseString solution;

TEST(hello) {
    std::string s = "hello";
    solution.reverseString(s);
    expectEqual("olleh", s);
}

TEST(even) {
    std::string s = "Hannah";
    solution.reverseString(s);
    expectEqual("hannaH", s);
}
""",
    versions=[
        dict(
            name='Second array',
            idea='Write the characters backwards into a copy.',
            approach=r"""
**Copy.** The original stays readable while the copy is filled. Afterwards, the copy is written back.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the copy.
""",
            code=r"""
class ReverseString {
public:
    void reverseString(std::string& s) {
        std::string copy = s;
        for (int i = 0; i < std::ssize(s); ++i) s[i] = copy[std::ssize(s) - 1 - i];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(t) {
  const c = [...t], s = c.slice(), n = c.length; A.step('Make a copy.', A.chars('s', s), A.chars('copy', c)); for (let i = 0; i < n; i++) { s[i] = c[n - 1 - i]; A.step(`Index ${i} gets ${s[i]} from the copy at ${n - 1 - i}.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.chars('copy', c, { hl: { [n - 1 - i]: 'cur' } })); } A.step(`${s.join('')}.`, A.text('Result', s.join(''), 'ok'));
}
A.scenario('Odd length', '"hello"', () => run('hello'));
A.scenario('Even length', '"Hannah"', () => run('Hannah'));
""",
        ),
        dict(
            name='Two pointers',
            idea='Swap the outermost pair and move both pointers inward.',
            approach=r"""
**Swap ends.** `l = 0`, `r = n - 1`; swap and move inward until they meet.

* Time: **O(n)** — n/2 swaps.
* Space: **O(1)** — one temporary.
""",
            code=r"""
class ReverseString {
public:
    void reverseString(std::string& s) {
        for (int l = 0, r = std::ssize(s) - 1; l < r; ++l, --r) {
            std::swap(s[l], s[r]);
        }
    }
};
""",
            trace=r"""
function run(str) {
  const s = [...str];
  for (let l = 0, r = s.length - 1; l < r; l++, r--) { [s[l], s[r]] = [s[r], s[l]]; A.step(`Swap positions ${l} and ${r}.`, A.arr('s', s, { ptr: [[l, 'l'], [r, 'r']], hl: { [l]: 'ok', [r]: 'ok' } })); }
  A.step(`Reversed: "${s.join('')}".`, A.text('Result', s.join(''), 'ok'));
}
A.scenario('hello', 's = "hello"', () => run('hello'));
""",
        ),
    ],
)
