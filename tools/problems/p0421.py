"""421. Maximum XOR of Two Numbers in an Array"""

PROBLEM = dict(
    num=421,
    slug='maximum-xor-of-two-numbers-in-an-array',
    title='Maximum XOR of Two Numbers in an Array',
    diff='Medium',
    topic='Trie',
    spec=r"""
Return the largest value of `nums[i] XOR nums[j]` with `0 <= i <= j < n`.

**Example**
```
[3,10,5,25,2,8]                         → 28   (5 XOR 25)
[14,70,53,83,49,91,36,80,92,51,66,70]   → 127
```

**Constraints**
* `1 <= n <= 2 * 10^5`, `0 <= nums[i] <= 2^31 - 1`
""",
    test=r"""
static MaximumXor solution;

TEST(examples) {
    expectEqual(28, solution.findMaximumXOR({3, 10, 5, 25, 2, 8}));
    expectEqual(127, solution.findMaximumXOR({14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70}));
    expectEqual(0, solution.findMaximumXOR({7}));
    expectEqual(2147483647, solution.findMaximumXOR({0, 2147483647}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Compute the XOR of every pair.',
            approach=r"""
**Brute force.** Simple, but too slow for 200 000 numbers.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j) best = std::max(best, nums[i] ^ nums[j]);
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; const W = Math.max(...a).toString(2).length, B = x => [...x.toString(2).padStart(W, '0')]; A.step('Compare each pair.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) { const x = a[i] ^ a[j], o = x > b; b = Math.max(b, x); A.step(`${a[j]} XOR ${a[i]} = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: 'cur' } }), A.grid('bits and XOR', [B(a[j]), B(a[i]), B(x)], { hl: Object.fromEntries(B(x).flatMap((c, k) => (c === '1' ? [[`2,${k}`, o ? 'ok' : 'sel']] : []))) }), A.vars({ best: b })); } A.step(`Largest XOR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[3,10,5,12]', () => run([3, 10, 5, 12]));
""",
        ),
        dict(
            name='Bit by bit with a set',
            idea='Try to set each bit of the answer, from the highest to the lowest.',
            approach=r"""
**Greedy with prefixes.** Assume the next bit can be 1. For this, two number prefixes `p` and `q` with `p XOR q = candidate` must exist, which means that `p XOR candidate` is in the set of prefixes. If not, the bit stays 0.

* Time: **O(31 · n)** — one set per bit.
* Space: **O(n)** — the prefixes of one round.
""",
            code=r"""
class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        int best = 0;
        for (int b = 30; b >= 0; --b) {
            int candidate = (best >> b) | 1;  // best has zeros from bit b on
            MyHashSet<int> prefixes;
            for (int x : nums) {
                prefixes.insert(x >> b);
                if (!prefixes.contains((x >> b) ^ candidate)) continue;
                best |= 1 << b;
                break;
            }
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, W) {
  const B = (x, w) => x.toString(2).padStart(w, '0'); let b = 0; A.step(`${W} bits are enough for these numbers.`, A.arr('nums', a), A.arr('in binary', a.map(x => B(x, W)))); for (let k = W - 1; k >= 0; k--) { const c = (b >> k) | 1, P = a.map(x => x >> k), w = W - k; let q = null; for (let i = 0; i < a.length && !q; i++) for (let j = 0; j < i; j++) if ((P[i] ^ P[j]) === c) { q = [i, j]; break; } if (q) b |= 1 << k; A.step(q ? `Can the answer begin with ${B(c, w)}? Yes: ${B(P[q[1]], w)} XOR ${B(P[q[0]], w)}.` : `Can the answer begin with ${B(c, w)}? No pair, so this bit is 0.`, A.arr('prefixes', P.map(x => B(x, w)), { hl: q ? { [q[0]]: 'ok', [q[1]]: 'ok' } : {} }), A.vars({ best: B(b, W) })); } A.step(`${B(b, W)} is ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five bits', '[3,10,5,25,2,8]', () => run([3, 10, 5, 25, 2, 8], 5));
""",
        ),
        dict(
            name='Walk against the bits',
            idea='In a binary trie, choose the opposite bit at each level whenever it exists.',
            approach=r"""
**Trie of bits.** Insert each number from its highest bit on. The best partner is found by going to the child with the opposite bit at each level: a higher bit in the XOR is worth more than all lower ones together. Only if this child is missing, take the equal bit.

* Time: **O(31 · n)** — 31 levels to insert and to search.
* Space: **O(31 · n)** — up to 31 nodes per number.
""",
            code=r"""
class MaximumXor {
public:
    int findMaximumXOR(const std::vector<int>& nums) {
        std::vector<std::vector<int>> child(31 * nums.size() + 1, std::vector<int>(2));
        int size = 1, best = 0;
        for (int x : nums) {
            int node = 0;
            for (int b = 30; b >= 0; --b) {
                int bit = (x >> b) & 1;
                if (child[node][bit] == 0) child[node][bit] = size++;
                node = child[node][bit];
            }
            int partner = 0, xor_ = 0;
            for (int b = 30; b >= 0; --b) {
                int wanted = 1 - ((x >> b) & 1);
                if (child[partner][wanted] != 0) {
                    xor_ |= 1 << b;
                    partner = child[partner][wanted];
                } else partner = child[partner][1 - wanted];
            }
            best = std::max(best, xor_);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, W) {
  const R = A.node('·'), B = x => x.toString(2).padStart(W, '0'); let b = 0; A.step(`${W} bits are enough for these numbers. Left child: 0, right child: 1.`, A.arr('nums', a), A.arr('in binary', a.map(B))); for (const x of a) { let n = R; const P = {}; for (const c of B(x)) { const k = c === '0' ? 'left' : 'right'; n[k] ??= A.node(c); n = n[k]; P[n.id] = 'cur'; } A.step(`Insert ${x} = ${B(x)}.`, A.tree('trie', R, { hl: P }), A.vars({ best: b })); if (x === a[0]) continue; n = R; let y = ''; const Q = {}; for (const c of B(x)) { const w = c === '0' ? 'right' : 'left', o = w === 'left' ? 'right' : 'left'; n = n[w] || n[o]; y += n.val; Q[n.id] = n.val !== c ? 'ok' : 'bad'; } const p = parseInt(y, 2); b = Math.max(b, x ^ p); A.step(`Partner for ${B(x)}: ${y} = ${p}, XOR ${x ^ p}. Green levels have the opposite bit.`, A.tree('trie', R, { hl: Q }), A.vars({ best: b })); } A.step(`Largest XOR ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four bits', '[3,10,5,12,6]', () => run([3, 10, 5, 12, 6], 4));
A.scenario('Five bits', '[3,10,5,25]', () => run([3, 10, 5, 25], 5));
""",
        ),
    ],
)
