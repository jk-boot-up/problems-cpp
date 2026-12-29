"""165. Compare Version Numbers"""

PROBLEM = dict(
    num=165,
    slug='compare-version-numbers',
    title='Compare Version Numbers',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Compare two version strings made of revisions separated by dots. Revisions compare as integers (leading zeros ignored); a missing revision
counts as 0. Return `-1`, `0` or `1`.

**Example**
```
"1.2", "1.10" → -1,   "1.01", "1.001" → 0,   "1.0", "1.0.0.0" → 0
```

**Constraints**
* `1 <= length <= 500`; revisions fit in 32 bits.
""",
    test=r"""
static CompareVersionNumbers solution;

static void compares(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.compareVersion(a, b));
}

TEST(comparesTable) {
    compares("1.2", "1.10", -1);
    compares("1.01", "1.001", 0);
    compares("1.0", "1.0.0.0", 0);
    compares("0.1", "1.1", -1);
    compares("1.0.1", "1", 1);
}
""",
    versions=[
        dict(
            name='Split at the points',
            idea='Convert all parts to numbers and compare them in pairs.',
            approach=r"""
**Library split.** Missing parts count as 0.

* Time: **O(m + n)** — splitting and comparing.
* Space: **O(m + n)** — the parts.
""",
            code=r"""
class CompareVersionNumbers {
public:
    int compareVersion(const std::string& version1, const std::string& version2) {
        std::vector<std::string> a = split(version1, '.');
        std::vector<std::string> b = split(version2, '.');
        for (int i = 0; i < std::max(static_cast<int>(a.size()), static_cast<int>(b.size())); ++i) {
            int x = i < std::ssize(a) ? std::stoi(a[i]) : 0;
            int y = i < std::ssize(b) ? std::stoi(b[i]) : 0;
            if (x != y) return (x > y) - (x < y);
        }
        return 0;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(p, q) {
  const a = p.split('.'), b = q.split('.'); A.step('Split both versions at the points.', A.text('version1', p), A.text('version2', q)); A.step('Compare the parts as numbers.', A.arr('parts 1', a), A.arr('parts 2', b)); for (let i = 0; i < Math.max(a.length, b.length); i++) { const x = +(a[i] || 0), y = +(b[i] || 0), e = x === y; A.step(`${x} and ${y}${i >= a.length || i >= b.length ? ' (a missing part is 0)' : ''}: ${e ? 'equal' : x < y ? 'the first version is older' : 'the first version is newer'}.`, A.arr('parts 1', a, { hl: { [i]: e ? 'ok' : 'cur' } }), A.arr('parts 2', b, { hl: { [i]: e ? 'ok' : 'cur' } })); if (!e) { A.step(`${x < y ? -1 : 1}.`, A.text('Result', x < y ? -1 : 1, 'ok')); return; } } A.step('All parts are equal.', A.text('Result', 0, 'ok'));
}
A.scenario('Numbers, not text', '1.2 and 1.10', () => run('1.2', '1.10'));
A.scenario('Missing parts', '1.0 and 1.0.0', () => run('1.0', '1.0.0'));
""",
        ),
        dict(
            name='Revision-wise parsing',
            idea='Compare revision by revision as integers, treating missing revisions as 0.',
            approach=r"""
**Two pointers.** Parse the next revision of each string digit by digit (0 if exhausted) and compare; continue while either string has
characters left.

* Time: **O(m + n)** — each character once.
* Space: **O(1)** — no splitting.
""",
            code=r"""
class CompareVersionNumbers {
public:
    int compareVersion(const std::string& version1, const std::string& version2) {
        int i = 0, j = 0;
        while (i < std::ssize(version1) || j < std::ssize(version2)) {
            int a = 0, b = 0;
            while (i < std::ssize(version1) && version1[i] != '.') a = a * 10 + (version1[i++] - '0');
            while (j < std::ssize(version2) && version2[j] != '.') b = b * 10 + (version2[j++] - '0');
            if (a != b) return a < b ? -1 : 1;
            ++i;
            ++j;
        }
        return 0;
    }
};
""",
            trace=r"""
function run(a, b) {
  const x = a.split('.'), y = b.split('.'), n = Math.max(x.length, y.length);
  for (let k = 0; k < n; k++) {
    const p = +(x[k] || 0), q = +(y[k] || 0);
    A.step(`Revision ${k}: ${x[k] ?? '(missing)'} → ${p} vs ${y[k] ?? '(missing)'} → ${q}.`, A.arr('version1', x, { hl: { [k]: p === q ? 'ok' : 'cur' } }), A.arr('version2', y, { hl: { [k]: p === q ? 'ok' : 'cur' } }));
    if (p !== q) { A.step(`${p} ${p < q ? '<' : '>'} ${q}.`, A.text('Result', p < q ? -1 : 1, 'ok')); return; }
  }
  A.step('Every revision is equal.', A.text('Result', 0, 'ok'));
}
A.scenario('Numeric, not text', 'version1 = "1.2", version2 = "1.10"', () => run('1.2', '1.10'));
""",
        ),
    ],
)
