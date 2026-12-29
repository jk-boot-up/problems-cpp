"""670. Maximum Swap"""

PROBLEM = dict(
    num=670,
    slug='maximum-swap',
    title='Maximum Swap',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Swap two digits of `num` at most once to get the largest possible number.

**Example**
```
2736 → 7236
9973 → 9973
```

**Constraints**
* `0 <= num <= 10^8`
""",
    test=r"""
static MaximumSwap solution;

TEST(examples) {
    expectEqual(7236, solution.maximumSwap(2736));
    expectEqual(9973, solution.maximumSwap(9973));
    expectEqual(9913, solution.maximumSwap(1993));
    expectEqual(98863, solution.maximumSwap(98368));
    expectEqual(0, solution.maximumSwap(0));
}
""",
    versions=[
        dict(
            name='Try all swaps',
            idea='Swap each pair of digits and keep the largest number.',
            approach=r"""
**Brute force.** At most nine digits, so at most 36 pairs. Swap, compare, swap back.

* Time: **O(n³)** — n² pairs, each building a number of n digits.
* Space: **O(n)** — the digits.
""",
            code=r"""
class MaximumSwap {
public:
    int maximumSwap(int num) {
        std::string d = std::to_string(num);
        int best = num;
        for (int i = 0; i < std::ssize(d); ++i) {
            for (int j = i + 1; j < std::ssize(d); ++j) {
                swap(d, i, j);
                best = std::max(best, std::stoi(d));
                swap(d, i, j);
            }
        }
        return best;
    }

private:
    void swap(std::string& d, int i, int j) { std::swap(d[i], d[j]); }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n) {
  const s = String(n); let b = n; A.step('Try every pair of positions.', A.chars('digits', s)); for (let i = 0; i < s.length; i++) for (let j = i + 1; j < s.length; j++) { const d = [...s]; [d[i], d[j]] = [d[j], d[i]]; const v = +d.join(''), w = v > b; if (w) b = v; A.step(`Swap positions ${i} and ${j}: ${d.join('')}${w ? ', new best' : ''}.`, A.chars('digits', d.join(''), { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Largest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Swap to the front', '2736', () => run(2736));
""",
        ),
        dict(
            name='Last position of each digit',
            idea='For the first digit that has a larger one after it, swap with the last occurrence of the largest.',
            approach=r"""
**Leftmost improvement.** Record the last position of every digit 0–9. Go from left to right; for each digit check from 9 downwards whether a larger digit still follows. The first hit is the best swap, and its last occurrence is best because the small digit then moves furthest right.

* Time: **O(n)** — up to nine checks for each of the `n` digits.
* Space: **O(n)** — the digits, at most nine.
""",
            code=r"""
class MaximumSwap {
public:
    int maximumSwap(int num) {
        std::string d = std::to_string(num);
        std::vector<int> last(10);
        for (int i = 0; i < std::ssize(d); ++i) last[d[i] - '0'] = i;
        for (int i = 0; i < std::ssize(d); ++i) {
            for (int big = 9; big > d[i] - '0'; --big) {
                if (last[big] <= i) continue;
                d[last[big]] = d[i];
                d[i] = static_cast<char>('0' + big);
                return std::stoi(d);
            }
        }
        return num;
    }
};
""",
            trace=r"""
function run(num) {
  const d = [...String(num)], l = {}; d.forEach((x, i) => (l[x] = i)); A.step('Note the last position of each digit.', A.chars('digits', d.join('')), A.map('last', l)); for (let i = 0; i < d.length; i++) for (let b = 9; b >= +d[i]; b--) { if (b === +d[i]) { A.step(`No digit after position ${i} is larger than ${d[i]}.`, A.chars('digits', d.join(''), { hl: { [i]: 'sel' } }), A.map('last', l)); break; } if (l[b] > i) { A.step(`${d[i]} at ${i}: the largest later digit is ${b}, last at ${l[b]}.`, A.chars('digits', d.join(''), { hl: { [i]: 'cur', [l[b]]: 'ok' } }), A.map('last', l)); d[l[b]] = d[i]; d[i] = String(b); A.step('Swap them.', A.chars('digits', d.join(''), { hl: { [i]: 'ok', [l[b]]: 'cur' } })); A.step(`Result: ${d.join('')}.`, A.text('Result', d.join(''), 'ok')); return; } } A.step('The digits never rise: nothing to gain.', A.text('Result', num, 'ok'));
}
A.scenario('Swap with the last 9', '1993', () => run(1993));
A.scenario('Already the largest', '9973', () => run(9973));
A.scenario('Improve inside', '98368', () => run(98368));
""",
        ),
    ],
)
