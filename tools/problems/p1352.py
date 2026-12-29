"""1352. Product of the Last K Numbers"""

PROBLEM = dict(
    num=1352,
    slug='product-of-the-last-k-numbers',
    title='Product of the Last K Numbers',
    diff='Medium',
    topic='Design',
    spec=r"""
`add(num)` appends a number to a stream. `getProduct(k)` returns the product of the last `k` numbers.

**Example**
```
add 3, 0, 2, 5, 4: getProduct(2) → 20, getProduct(3) → 40, getProduct(4) → 0
add 8:             getProduct(2) → 32
```

**Constraints**
* `0 <= num <= 100`, up to `4 * 10^4` calls, products fit in an `int`
""",
    test=r"""
TEST(examples) {
    ProductOfNumbers p;
    for (int x : std::vector<int>{3, 0, 2, 5, 4}) p.add(x);
    expectEqual(20, p.getProduct(2));
    expectEqual(40, p.getProduct(3));
    expectEqual(0, p.getProduct(4));
    p.add(8);
    expectEqual(32, p.getProduct(2));
}
""",
    versions=[
        dict(
            name='Multiply on demand',
            idea='Store the numbers and multiply the last k for each question.',
            approach=r"""
**Direct solution.** `add` is a list append; `getProduct` multiplies `k` numbers.

* Time: **O(k)** — per question; adding is O(1).
* Space: **O(n)** — the numbers.
""",
            code=r"""
class ProductOfNumbers {
    std::vector<int> numbers;

public:
    void add(int num) { numbers.push_back(num); }

    int getProduct(int k) {
        int product = 1;
        for (int i = std::ssize(numbers) - k; i < std::ssize(numbers); ++i) product *= numbers[i];
        return product;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k) {
  A.step('The numbers so far.', A.arr('numbers', a)); let p = 1; for (let i = a.length - k; i < a.length; i++) { p *= a[i]; A.step(`Multiply by ${a[i]}: ${p}.`, A.arr('numbers', a, { range: [a.length - k, a.length - 1], hl: { [i]: 'cur' } }), A.vars({ product: p })); } A.step(`getProduct(${k}) = ${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Last three numbers', '3, 0, 2, 5, 4', () => run([3, 0, 2, 5, 4], 3));
""",
        ),
        dict(
            name='Prefix products that restart at 0',
            idea='A quotient of two prefix products gives any product; a zero wipes out everything before it.',
            approach=r"""
**Prefix products.** Each entry is the product of all numbers since the last zero, with a 1 in front. The product of the last `k` is the last entry divided by the one `k` places earlier. A zero clears the list; if `k` reaches back to or beyond it, the product is 0.

* Time: **O(1)** — per call.
* Space: **O(n)** — the prefix products.
""",
            code=r"""
class ProductOfNumbers {
    std::vector<int> prefix = {1};

public:
    void add(int num) {
        if (num == 0) {
            prefix.clear();
            prefix.push_back(1);
        } else prefix.push_back(prefix.back() * num);
    }

    int getProduct(int k) {
        int n = std::ssize(prefix);
        return k >= n ? 0 : prefix.back() / prefix[n - 1 - k];
    }
};
""",
            trace=r"""
function run(ops) {
  let p = [1]; A.step('Start with the empty product 1.', A.arr('prefix products', p)); const S = []; for (const [o, x] of ops) { if (o === 'add') { S.push(x); if (!x) p = [1]; else p.push(p.at(-1) * x); A.step(x ? `add(${x}): the new prefix product is ${p.at(-1)}.` : 'add(0): start again.', A.arr('stream', S, { hl: { [S.length - 1]: 'cur' } }), A.arr('prefix products', p, { hl: { [p.length - 1]: 'cur' } })); } else { const n = p.length, z = x >= n, r = z ? 0 : p[n - 1] / p[n - 1 - x]; A.step(z ? `getProduct(${x}): a zero is among them, so 0.` : `getProduct(${x}) = ${p[n - 1]} / ${p[n - 1 - x]} = ${r}.`, A.arr('stream', S, { range: [S.length - x, S.length - 1] }), A.arr('prefix products', p, { hl: z ? {} : { [n - 1]: 'ok', [n - 1 - x]: 'alt' } }), A.text('Result', r, 'ok')); } }
}
A.scenario('A zero in the stream', '3, 0, 2, 5, 4', () => run([['add', 3], ['add', 0], ['add', 2], ['add', 5], ['add', 4], ['get', 2], ['get', 3], ['get', 4], ['add', 8], ['get', 2]]));
A.scenario('Without zeros', '2, 3, 7', () => run([['add', 2], ['add', 3], ['add', 7], ['get', 1], ['get', 3]]));
""",
        ),
    ],
)
