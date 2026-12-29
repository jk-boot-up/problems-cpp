"""1291. Sequential Digits"""

PROBLEM = dict(
    num=1291,
    slug='sequential-digits',
    title='Sequential Digits',
    diff='Medium',
    topic='Enumeration',
    spec=r"""
A number has **sequential digits** if each digit is one more than the previous (like `1234`). Return all such numbers in `[low, high]`,
sorted.

**Example**
```
low = 100,  high = 300   → [123,234]
low = 1000, high = 13000 → [1234,2345,3456,4567,5678,6789,12345]
```

**Constraints**
* `10 <= low <= high <= 10^9`
""",
    test=r"""
static SequentialDigits solution;

TEST(examples) {
    expectEqual({123, 234}, solution.sequentialDigits(100, 300));
    expectEqual({1234, 2345, 3456, 4567, 5678, 6789, 12345}, solution.sequentialDigits(1000, 13000));
    expectEqual(36, std::ssize(solution.sequentialDigits(10, 1'000'000'000)));
    expectEqual({}, solution.sequentialDigits(58, 66));
}
""",
    versions=[
        dict(
            name='Enumerate by length and start',
            idea='There are only 36 numbers with consecutive increasing digits; generate them in order and keep those in range.',
            approach=r"""
**Enumerate.** Such a number is fixed by its length `L` (2..9) and first digit `s` (1..10-L). Loop over lengths, then starts; within a length
the numbers increase with the start, and longer numbers are bigger, so they come out sorted. Each is a substring of `"123456789"`.

* Time: **O(1)** — 36 candidates.
* Space: **O(1)**.
""",
            code=r"""
class SequentialDigits {
public:
    std::vector<int> sequentialDigits(int low, int high) {
        std::string digits = "123456789";
        std::vector<int> out;
        for (int len = 2; len <= 9; ++len)
            for (int start = 0; start + len <= 9; ++start) {
                int v = std::stoi(digits.substr(start, len));
                if (v >= low && v <= high) out.push_back(v);
            }
        return out;
    }
};
""",
            trace=r"""
function run(low, high) {
  const digits = '123456789', out = [];
  A.step(`Every answer is a slice of "123456789". Try every length, then every start, keeping slices in [${low}, ${high}].`, A.chars('digits', digits));
  for (let len = 2; len <= 9; len++) {
    const cands = []; for (let s = 0; s + len <= 9; s++) cands.push(+digits.slice(s, s + len));
    const keep = cands.filter(v => v >= low && v <= high);
    if (cands[cands.length - 1] < low) continue;
    out.push(...keep);
    A.step(`Length ${len}: ${cands.join(', ')}. Keep ${keep.length ? keep.join(', ') : 'none'}.`, A.arr(`length ${len}`, cands, { hl: Object.fromEntries(cands.map((v, i) => [i, v >= low && v <= high ? 'ok' : 'dim'])) }), A.arr('result', out));
    if (cands[0] > high) break;
  }
  A.step(`${out.length} number${out.length === 1 ? '' : 's'}, already sorted.`, A.arr('result', out));
}
A.scenario('Example', '1000..13000', () => run(1000, 13000));
A.scenario('Three digits', '100..300', () => run(100, 300));
""",
        ),
        dict(
            name='Queue of growing numbers',
            idea='Append the next digit to each number, from short to long.',
            approach=r"""
**Breadth-first.** Begin with 1 to 9. Each number whose last digit is below 9 creates one longer number. The queue delivers all numbers in increasing order, without sorting.

* Time: **O(1)** — there are only 45 numbers with one to nine digits.
* Space: **O(1)** — at most nine numbers wait.
""",
            code=r"""
class SequentialDigits {
public:
    std::vector<int> sequentialDigits(int low, int high) {
        std::vector<int> out;
        std::queue<int> queue;
        queue.push(1);
        queue.push(2);
        queue.push(3);
        queue.push(4);
        queue.push(5);
        queue.push(6);
        queue.push(7);
        queue.push(8);
        queue.push(9);
        while (!queue.empty()) {
            int x = queue.front();
            queue.pop();
            int last = x % 10;
            if (x >= low && x <= high) out.push_back(x);
            if (last < 9) queue.push(10 * x + last + 1);
        }
        return out;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(l, h) {
  const Q = [1, 2, 3, 4, 5, 6, 7, 8, 9], O = []; const V = () => [A.arr('queue', Q, { noIdx: true }), A.arr('result', O, { noIdx: true })]; A.step(`Numbers between ${l} and ${h}.`, V()); while (Q.length) { const x = Q.shift(), d = x % 10, i = x >= l && x <= h; if (x > h) { A.step(`${x} is too large, and so are all following numbers.`, V()); break; } if (i) O.push(x); if (d < 9) Q.push(10 * x + d + 1); A.step(`${x}: ${i ? 'inside the range' : 'too small'}${d < 9 ? `, append ${10 * x + d + 1}` : ', ends with 9'}.`, V()); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three digits', '100 to 300', () => run(100, 300));
A.scenario('Two digits', '40 to 90', () => run(40, 90));
""",
        ),
    ],
)
