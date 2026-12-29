"""1611. Minimum One Bit Operations to Make Integers Zero"""

PROBLEM = dict(
    num=1611,
    slug='minimum-one-bit-operations-to-make-integers-zero',
    title='Minimum One Bit Operations to Make Integers Zero',
    diff='Hard',
    topic='Bit Manipulation',
    spec=r"""
Two operations are allowed on the binary form of `n`: flip bit 0; or flip bit `i` if bit `i - 1` is 1 and all bits below it are 0. Return the fewest operations to reach 0.

**Example**
```
3 → 2   (11 → 01 → 00)
6 → 4   (110 → 010 → 011 → 001 → 000)
```

**Constraints**
* `0 <= n <= 10^9`
""",
    test=r"""
static OneBitOperations solution;

TEST(examples) {
    expectEqual(2, solution.minimumOneBitOperations(3));
    expectEqual(4, solution.minimumOneBitOperations(6));
    expectEqual(0, solution.minimumOneBitOperations(0));
    expectEqual(14, solution.minimumOneBitOperations(9));
    expectEqual(1023, solution.minimumOneBitOperations(512));
}
""",
    versions=[
        dict(
            name='Recursion over the highest bit',
            idea='A lone bit k needs 2^(k+1) - 1 steps; the other bits save theirs.',
            approach=r"""
**Going the same way.** From `2^k` to 0 it takes `2^(k+1) - 1` operations: first produce a 1 at `k - 1`, flip bit `k`, then remove the lower one. On the way, the lower part passes through all its states, including the lower part of `n`. The steps to that point are already done: `f(n) = 2^(k+1) - 1 - f(n without bit k)`.

* Time: **O(log n)** — one call per 1 bit.
* Space: **O(log n)** — recursion depth.
""",
            code=r"""
class OneBitOperations {
public:
    int minimumOneBitOperations(int n) {
        if (n == 0) return 0;
        int high = static_cast<int>(std::bit_floor(static_cast<unsigned>(n)));
        return 2 * high - 1 - minimumOneBitOperations(n ^ high);
    }
};
""",
            tc='logn',
            sc='logn',
            trace=r"""
function run(n) {
  const w = n.toString(2).length, B = x => x.toString(2).padStart(w, '0'), K = []; A.step(`${n} is ${B(n)}.`, A.chars('n', B(n))); const f = x => { if (!x) { A.step('0 needs no operation.', A.chars('number', B(0)), A.stack('open calls', K.map(B))); return 0; } const h = 2 ** (x.toString(2).length - 1); K.push(x); A.step(`${B(x)}: the highest bit alone would need ${2 * h - 1}.`, A.chars('number', B(x), { hl: { [w - x.toString(2).length]: 'cur' } }), A.stack('open calls', K.map(B))); const r = f(x ^ h); A.step(`f(${B(x)}) = ${2 * h - 1} − ${r} = ${2 * h - 1 - r}.`, A.chars('number', B(x), { hl: Object.fromEntries([...B(x)].map((c, i) => [i, c === '1' ? 'ok' : ''])) }), A.stack('open calls', K.map(B))); K.pop(); return 2 * h - 1 - r; }; const r = f(n); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Three ones', 'n = 13', () => run(13));
""",
        ),
        dict(
            name='Position in the Gray code',
            idea='The allowed operations are exactly the steps of the Gray code, so the answer is the index of n in it.',
            approach=r"""
**Gray code.** In every state, at most two operations are possible: one goes forward in the Gray code sequence `0, 1, 3, 2, 6, 7, 5, 4, …`, one goes back. So the fewest steps from `n` to 0 are its index. The `i`-th Gray number is `i ^ (i >> 1)`; the inverse is the XOR of all right shifts of `n`.

* Time: **O(log n)** — one step per bit.
* Space: **O(1)**
""",
            code=r"""
class OneBitOperations {
public:
    int minimumOneBitOperations(int n) {
        int index = 0;
        for (; n > 0; n >>= 1) index ^= n;
        return index;
    }
};
""",
            trace=r"""
function run(n) {
  const w = n.toString(2).length, B = x => x.toString(2).padStart(w, '0'); A.step(`${n} is ${B(n)}. XOR all its right shifts.`, A.chars('n', B(n))); let r = 0; const o = n; for (let x = n; x; x >>= 1) { const q = r; r ^= x; A.step(`${B(q)} XOR ${B(x)} = ${B(r)}.`, A.chars('shifted', B(x)), A.chars('index', B(r), { hl: Object.fromEntries([...B(r)].map((c, i) => [i, c !== B(q)[i] ? 'ok' : ''])) })); } const S = []; for (let i = r; i >= 0; i--) S.push(B(i ^ (i >> 1))); A.step(`${B(r)} is ${r}: ${o} stands at index ${r} of the Gray code.`, A.vars({ index: r })); A.step(`The way back to 0 changes one bit at a time.`, A.arr('states', S.length > 16 ? [...S.slice(0, 8), '…', ...S.slice(-7)] : S, { noIdx: true })); A.step(`${r} operations.`, A.text('Result', r, 'ok'));
}
A.scenario('Three bits', 'n = 6', () => run(6));
A.scenario('Four bits', 'n = 9', () => run(9));
""",
        ),
    ],
)
