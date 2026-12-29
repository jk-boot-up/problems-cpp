"""2269. Find the K-Beauty of a Number"""

PROBLEM = dict(
    num=2269,
    slug='find-the-k-beauty-of-a-number',
    title='Find the K-Beauty of a Number',
    diff='Easy',
    topic='Math',
    spec=r"""
Return how many substrings of length `k` of the number `num` are divisors of `num`. Leading zeros are allowed, 0 is not a divisor.

**Example**
```
num = 240, k = 2    → 2   (24, 40)
num = 430043, k = 2 → 2   (43 twice)
```

**Constraints**
* `1 <= num <= 10^9`, `1 <= k <= number of digits`
""",
    test=r"""
static KBeauty solution;

TEST(examples) {
    expectEqual(2, solution.divisorSubstrings(240, 2));
    expectEqual(2, solution.divisorSubstrings(430043, 2));
    expectEqual(1, solution.divisorSubstrings(7, 1));
    expectEqual(1, solution.divisorSubstrings(1000000000, 10));
}
""",
    versions=[
        dict(
            name='Cut substrings',
            idea='Take each substring and convert it to a number.',
            approach=r"""
**Direct translation.** `parseInt` ignores leading zeros.

* Time: **O(k · log num)** — `k` digits per window.
* Space: **O(log num)** — the text.
""",
            code=r"""
class KBeauty {
public:
    int divisorSubstrings(int num, int k) {
        std::string s = std::to_string(num);
        int beauty = 0;
        for (int i = 0; i + k <= std::ssize(s); ++i) {
            long long part = std::stoll(s.substr(i, k));
            if (part != 0 && num % part == 0) ++beauty;
        }
        return beauty;
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n, k) {
  const s = String(n); let b = 0; A.step(`All substrings of length ${k}.`, A.chars('num', s)); for (let i = 0; i + k <= s.length; i++) { const p = +s.slice(i, i + k), o = p > 0 && n % p === 0; if (o) b++; A.step(`"${s.slice(i, i + k)}" is ${p}: ${p ? (o ? 'a divisor' : 'not a divisor') : 'not allowed'}.`, A.chars('num', s, { range: [i, i + k - 1], hl: Object.fromEntries([...Array(k).keys()].map(j => [i + j, o ? 'ok' : 'bad'])) }), A.vars({ beauty: b })); } A.step(`Beauty ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Zeros inside', 'num = 430043, k = 2', () => run(430043, 2));
""",
        ),
        dict(
            name='Cut windows with modulo',
            idea='The last k digits are a remainder; dropping one digit gives the next window.',
            approach=r"""
**No strings.** `rest % 10^k` is the window at the end of `rest`; `rest / 10` moves it to the left. The last window is reached when `rest` has only `k` digits, that is, below `10^k`.

* Time: **O(log num)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class KBeauty {
public:
    int divisorSubstrings(int num, int k) {
        long long size = 1;
        while (k-- > 0) size *= 10;
        int beauty = 0;
        for (long long rest = num;; rest /= 10) {
            long long part = rest % size;
            if (part > 0 && num % part == 0) ++beauty;
            if (rest < size) return beauty;
        }
    }
};
""",
            trace=r"""
function run(n, k) {
  const s = String(n), z = 10 ** k; let r = n, b = 0, e = s.length; A.step(`Windows of ${k} digits from the right.`, A.chars('num', s)); for (;;) { const p = r % z, o = p > 0 && n % p === 0; if (o) b++; A.step(`${r} mod ${z} = ${p}: ${p ? `${n} mod ${p} = ${n % p}` : '0 is not a divisor'}.`, A.chars('num', s, { range: [e - k, e - 1], hl: Object.fromEntries([...Array(k).keys()].map(i => [e - 1 - i, o ? 'ok' : 'bad'])) }), A.vars({ beauty: b })); if (r < z) break; r = Math.floor(r / 10); e--; } A.step(`Beauty ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Zeros inside', 'num = 430043, k = 2', () => run(430043, 2));
A.scenario('Single digits', 'num = 1248, k = 1', () => run(1248, 1));
""",
        ),
    ],
)
