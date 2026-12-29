"""1652. Defuse the Bomb"""

PROBLEM = dict(
    num=1652,
    slug='defuse-the-bomb',
    title='Defuse the Bomb',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Replace every number of a circular array at the same time: by the sum of the next `k` numbers if `k > 0`, of the previous `-k` numbers if `k < 0`, and by 0 if `k == 0`.

**Example**
```
[5,7,1,4], k = 3  → [12,10,16,13]
[1,2,3,4], k = 0  → [0,0,0,0]
[2,4,9,3], k = -2 → [12,5,6,13]
```

**Constraints**
* `1 <= n <= 100`, `|k| < n`
""",
    test=r"""
static DefuseTheBomb solution;

TEST(examples) {
    expectEqual({12, 10, 16, 13}, solution.decrypt({5, 7, 1, 4}, 3));
    expectEqual({0, 0, 0, 0}, solution.decrypt({1, 2, 3, 4}, 0));
    expectEqual({12, 5, 6, 13}, solution.decrypt({2, 4, 9, 3}, -2));
    expectEqual({0}, solution.decrypt({7}, 0));
}
""",
    versions=[
        dict(
            name='Add up every window',
            idea='Compute each sum on its own.',
            approach=r"""
**Direct solution.** For each position, add `|k|` numbers in the right direction.

* Time: **O(n · |k|)** — `|k|` additions per position.
* Space: **O(n)** — the result.
""",
            code=r"""
class DefuseTheBomb {
public:
    std::vector<int> decrypt(const std::vector<int>& code, int k) {
        int n = std::ssize(code), step = (k > 0) - (k < 0);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i)
            for (int j = step; j != k + step && k != 0; j += step) out[i] += code[(i + j + n) % n];
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const n = a.length, o = []; A.step(`Add ${Math.abs(k)} numbers for every position.`, A.arr('code', a)); for (let i = 0; i < n; i++) { const w = [...Array(Math.abs(k)).keys()].map(j => (i + (j + 1) * Math.sign(k) + n) % n); o.push(w.reduce((s, j) => s + a[j], 0)); A.step(`Position ${i}: ${w.map(j => a[j]).join(' + ')} = ${o[i]}.`, A.arr('code', a, { hl: { [i]: 'cur', ...Object.fromEntries(w.map(j => [j, 'ok'])) } }), A.arr('result', o)); } A.step('Done.', A.arr('Result', o));
}
A.scenario('Previous two numbers', '[2,4,9,3], k = -2', () => run([2, 4, 9, 3], -2));
""",
        ),
        dict(
            name='Circular window',
            idea='The sum for the next position is the old one plus one new and minus one old number.',
            approach=r"""
**One window for both signs.** For position 0 the window is `1..k` or `n + k..n - 1`. Compute its sum, then move it: add the number after its end, subtract its first one, with indices modulo `n`.

* Time: **O(n)** — constant work per position.
* Space: **O(n)** — the result.
""",
            code=r"""
class DefuseTheBomb {
public:
    std::vector<int> decrypt(const std::vector<int>& code, int k) {
        int n = std::ssize(code), sum = 0;
        std::vector<int> out(n);
        int from = k > 0 ? 1 : n + k, size = std::abs(k);
        for (int i = 0; i < size; ++i) sum += code[(from + i) % n];
        for (int i = 0; i < n; ++i) {
            out[i] = sum;
            sum += code[(from + size + i) % n] - code[(from + i) % n];
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, z = Math.abs(k), f = k > 0 ? 1 : n + k, o = []; let s = 0; for (let i = 0; i < z; i++) s += a[(f + i) % n]; const W = i => Object.fromEntries([...Array(z).keys()].map(j => [(f + i + j) % n, 'ok'])); A.step(`Each number becomes the sum of the ${z} ${k > 0 ? 'next' : 'previous'} ones.`, A.arr('code', a)); A.step(`The window of position 0 has the sum ${s}.`, A.arr('code', a, { hl: { 0: 'cur', ...W(0) } })); for (let i = 0; i < n; i++) { o.push(s); const x = a[(f + z + i) % n], y = a[(f + i) % n]; A.step(`Position ${i}: ${s}.${i < n - 1 ? ` Then add ${x} and subtract ${y}.` : ''}`, A.arr('code', a, { hl: { [i]: 'cur', ...W(i) } }), A.arr('result', o)); s += x - y; } A.step('Done.', A.arr('Result', o));
}
A.scenario('Next three numbers', '[5,7,1,4], k = 3', () => run([5, 7, 1, 4], 3));
A.scenario('Previous two numbers', '[2,4,9,3], k = -2', () => run([2, 4, 9, 3], -2));
""",
        ),
    ],
)
