"""179. Largest Number"""

PROBLEM = dict(
    num=179,
    slug='largest-number',
    title='Largest Number',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Given non-negative integers `nums`, arrange them so they form the largest possible number, and return it as a string.

**Example**
```
[10,2]          → "210"
[3,30,34,5,9]   → "9534330"
[0,0]           → "0"
```

**Constraints**
* `1 <= nums.length <= 100`, `0 <= nums[i] <= 10^9`
""",
    test=r"""
static LargestNumber solution;

TEST(examples) {
    expectEqual("210", solution.largestNumber({10, 2}));
    expectEqual("9534330", solution.largestNumber({3, 30, 34, 5, 9}));
    expectEqual("0", solution.largestNumber({0, 0}));
    expectEqual("1", solution.largestNumber({1}));
    expectEqual("43243432", solution.largestNumber({432, 43243}));
}
""",
    versions=[
        dict(
            name='Select the best number each time',
            idea='Search the number that should come next and move it to the front.',
            approach=r"""
**Selection sort.** `a` belongs before `b` if the text `a + b` is larger than `b + a`. In each round, go through the remaining numbers and keep the best one. The order rule is the same as with a library sort, only the sorting is slower.

* Time: **O(n² · L)** — `n` rounds, texts of length `L`.
* Space: **O(n · L)** — the numbers as texts.
""",
            code=r"""
class LargestNumber {
public:
    std::string largestNumber(const std::vector<int>& nums) {
        std::vector<std::string> rest;
        for (int x : nums) rest.push_back(std::to_string(x));
        std::string out;
        while (!rest.empty()) {
            int best = 0;
            for (int i = 1; i < std::ssize(rest); ++i)
                if (rest[i] + rest[best] > rest[best] + rest[i]) best = i;
            out += rest[best];
            rest.erase(rest.begin() + best);
        }
        return out[0] == '0' ? "0" : out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const R = a.map(String); let o = ''; A.step('Which number should be the first?', A.arr('rest', R)); while (R.length) { let b = R[0]; const C = []; for (const s of R) if (s + b > b + s) { C.push(`${s} before ${b}`); b = s; } A.step(`Best number: ${b}${C.length ? ` (${C.join(', ')})` : ''}.`, A.arr('rest', R, { hl: { [R.indexOf(b)]: 'ok' } }), A.text('result', o || '(empty)')); R.splice(R.indexOf(b), 1); o += b; A.step(`Append ${b}.`, A.arr('rest', R, { noIdx: true }), A.text('result', o)); } if (o[0] === '0') o = '0'; A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Five numbers', '[3,30,34,5,9]', () => run([3, 30, 34, 5, 9]));
A.scenario('Smaller number first', '[10,2]', () => run([10, 2]));
""",
        ),
        dict(
            name='Sort by concatenation order',
            idea='Put a before b exactly when the string a+b beats b+a.',
            approach=r"""
**Custom order.** Compare two numbers by trying both orders: `a` goes first if `a + b > b + a` as strings. This order is transitive, so a
normal sort produces the best arrangement. If the biggest piece is `"0"`, every piece is zero: return `"0"`, not `"00"`.

* Time: **O(n log n · L)** — sorting with comparisons of length `L` (at most 20 characters).
* Space: **O(n · L)** — the strings.
""",
            code=r"""
class LargestNumber {
public:
    std::string largestNumber(const std::vector<int>& nums) {
        std::vector<std::string> parts(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) parts[i] = std::to_string(nums[i]);
        std::stable_sort(parts.begin(), parts.end(),
                         [](const std::string& a, const std::string& b) { return (b + a) < (a + b); });
        if (parts[0] == "0") return "0";
        return join(parts, "");
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.map(String);
  A.step('Turn the numbers into strings. Instead of comparing values, compare the two ways of gluing a pair together.', A.arr('pieces', a));
  for (let i = 1; i < a.length; i++) {
    let j = i;
    while (j > 0 && a[j] + a[j - 1] > a[j - 1] + a[j]) {
      A.step(`"${a[j]}${a[j - 1]}" > "${a[j - 1]}${a[j]}", so ${a[j]} should come before ${a[j - 1]}: swap.`, A.arr('pieces', a, { hl: { [j - 1]: 'bad', [j]: 'cur' } }));
      [a[j], a[j - 1]] = [a[j - 1], a[j]]; j--;
    }
    if (j > 0) A.step(`"${a[j - 1]}${a[j]}" ≥ "${a[j]}${a[j - 1]}": ${a[j]} stays after ${a[j - 1]}.`, A.arr('pieces', a, { hl: { [j - 1]: 'ok', [j]: 'cur' } }));
  }
  const res = a[0] === '0' ? '0' : a.join('');
  A.step(`Sorted in concatenation order. Joined: ${res}.`, A.arr('pieces', a, { hl: Object.fromEntries(a.map((_, i) => [i, 'ok'])) }), A.text('Result', res, 'ok'));
}
A.scenario('Classic', '[3,30,34,5,9]', () => run([3, 30, 34, 5, 9]));
A.scenario('Prefix trap', '[10,2]', () => run([10, 2]));
""",
        ),
    ],
)
