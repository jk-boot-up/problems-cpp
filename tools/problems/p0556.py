"""556. Next Greater Element III"""

PROBLEM = dict(
    num=556,
    slug='next-greater-element-iii',
    title='Next Greater Element III',
    diff='Medium',
    topic='Math',
    spec=r"""
Return the smallest integer greater than `n` that uses exactly the same digits, or `-1` if none exists or it exceeds 32 bits.

**Example**
```
12 → 21,   21 → -1,   2147483486 → -1
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static NextGreaterElementIII solution;

static void next(int n, int expected) { expectEqual(expected, solution.nextGreaterElement(n)); }

TEST(nextTable) {
    next(12, 21);
    next(21, -1);
    next(2147483486, -1);
    next(230241, 230412);
    next(1999999999, -1);
}
""",
    versions=[
        dict(
            name='Try all orders of the digits',
            idea='Build every permutation and keep the smallest number above n.',
            approach=r"""
**Brute force.** At most ten digits lead to many orders, and most of them are far away from `n`. Equal digits at the same place are tried only once. The result can exceed 32 bits, so a `long long` is used.

* Time: **O(d! · d)** — all orders of `d` digits.
* Space: **O(d)** — recursion depth.
""",
            code=r"""
class NextGreaterElementIII {
    long long best = 0;

public:
    int nextGreaterElement(int n) {
        best = LLONG_MAX;
        build(std::to_string(n), 0, n);
        return best > INT_MAX ? -1 : static_cast<int>(best);
    }

private:
    void build(const std::string& rest, long long number, int n) {
        if (rest.empty()) {
            if (number > n) best = std::min(best, number);
            return;
        }
        for (int i = 0; i < std::ssize(rest); ++i)
            if (static_cast<int>(rest.find(rest[i])) == i)
                build(rest.substr(0, i) + rest.substr(i + 1), 10 * number + rest[i] - '0', n);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let b = Infinity, c = 0; A.step(`Search the smallest number above ${n} with the same digits.`, A.chars('n', String(n))); const f = (r, x) => { if (!r) { const v = +x, g = v > n, o = g && v < b; if (o) b = v; c++; A.step(`${x}: ${!g ? (v === n ? 'the number itself' : 'too small') : o ? 'larger than n and the best so far' : 'larger than the best'}.`, A.chars('order', x, { hl: Object.fromEntries([...x].map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ best: b === Infinity ? 'none' : b, tested: c })); return; } for (let i = 0; i < r.length; i++) if (r.indexOf(r[i]) === i) f(r.slice(0, i) + r.slice(i + 1), x + r[i]); }; f(String(n), ''); const r = b > 2147483647 ? -1 : b; A.step(r < 0 ? 'No larger order exists.' : `${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('Four digits', '2341', () => run(2341));
A.scenario('Equal digits', '1313', () => run(1313));
A.scenario('Falling digits', '321', () => run(321));
""",
        ),
        dict(
            name='Next permutation of digits',
            idea='Apply next permutation to the digits; return -1 if there is none or it overflows 32 bits.',
            approach=r"""
**Next permutation.** Find the rightmost digit smaller than its right neighbour, swap it with the smallest larger digit to its right,
reverse the tail. Parse as `long long` and check the 32-bit limit.

* Time: **O(d)** — d ≤ 10 digits.
* Space: **O(d)** — the digit array.
""",
            code=r"""
class NextGreaterElementIII {
public:
    int nextGreaterElement(int n) {
        std::string d = std::to_string(n);
        int i = std::ssize(d) - 2;
        while (i >= 0 && d[i] >= d[i + 1]) --i;
        if (i < 0) return -1;
        int j = std::ssize(d) - 1;
        while (d[j] <= d[i]) --j;
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
        for (int l = i + 1, r = std::ssize(d) - 1; l < r; ++l, --r) {
            t = d[l];
            d[l] = d[r];
            d[r] = t;
        }
        long long value = std::stoll(d);
        return value > INT_MAX ? -1 : static_cast<int>(value);
    }
};
""",
            trace=r"""
function run(n) {
  const d = String(n).split('');
  let i = d.length - 2; while (i >= 0 && d[i] >= d[i + 1]) i--;
  A.step('From the right, find the first digit smaller than its right neighbour.', A.arr('digits', d, i >= 0 ? { hl: { [i]: 'cur' } } : {}));
  if (i < 0) { A.step('The digits never increase from right to left, so no larger arrangement exists.', A.text('Result', -1, 'bad')); return; }
  let j = d.length - 1; while (d[j] <= d[i]) j--;
  [d[i], d[j]] = [d[j], d[i]];
  A.step(`Swap it with ${d[i]}, the smallest larger digit to its right.`, A.arr('digits', d, { hl: { [i]: 'ok', [j]: 'alt' } }));
  const tail = d.splice(i + 1).reverse(); d.push(...tail);
  const v = +d.join('');
  A.step(`Reverse the tail to make it as small as possible: ${v}.${v > 2147483647 ? ' That exceeds 32 bits, so -1.' : ''}`, A.arr('digits', d, { hl: Object.fromEntries(tail.map((_, t) => [i + 1 + t, 'sel'])) }), A.text('Result', v > 2147483647 ? -1 : v, 'ok'));
}
A.scenario('230241', 'n = 230241', () => run(230241));
""",
        ),
    ],
)
