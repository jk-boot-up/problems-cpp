"""2791. Count Paths That Can Form a Palindrome in a Tree"""

PROBLEM = dict(
    num=2791,
    slug='count-paths-that-can-form-a-palindrome-in-a-tree',
    title='Count Paths That Can Form a Palindrome in a Tree',
    diff='Hard',
    topic='Tree',
    spec=r"""
A tree is given by `parent`; `s[i]` is the letter on the edge from `i` to its parent. Return the number of pairs `u < v` for which the letters on the path between them can be rearranged into a palindrome.

**Example**
```
parent = [-1,0,0,1,1,2], s = "acaabc" → 8
parent = [-1,0,0,0,0], s = "aaaaa"    → 10
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static PalindromePaths solution;

TEST(examples) {
    expectEqual(8LL, solution.countPalindromePaths({-1, 0, 0, 1, 1, 2}, "acaabc"));
    expectEqual(10LL, solution.countPalindromePaths({-1, 0, 0, 0, 0}, "aaaaa"));
    expectEqual(0LL, solution.countPalindromePaths({-1}, "a"));
    expectEqual(2LL, solution.countPalindromePaths({-1, 2, 0}, "xba"));
}
""",
    versions=[
        dict(
            name='Compare all pairs of masks',
            idea='Compute the masks and test every pair of nodes.',
            approach=r"""
**Without a map.** `x & (x - 1)` removes the lowest 1 bit; the result is 0 if there was at most one.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the masks.
""",
            code=r"""
class PalindromePaths {
public:
    long long countPalindromePaths(const std::vector<int>& parent, const std::string& s) {
        int n = std::ssize(parent);
        std::vector<int> mask(n);
        long long pairs = 0;
        for (int i = 0; i < n; ++i) {
            for (int v = i; v > 0; v = parent[v]) mask[i] ^= 1 << (s[v] - 'a');
            for (int j = 0; j < i; ++j) {
                int odd = mask[i] ^ mask[j];
                if ((odd & (odd - 1)) == 0) ++pairs;
            }
        }
        return pairs;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, s) {
  const n = P.length, L = [...new Set(s.slice(1))].sort(), M = P.map((_, i) => { let m = 0; for (let v = i; v > 0; v = P[v]) m ^= 1 << L.indexOf(s[v]); return m; }), T = m => L.filter((_, b) => m >> b & 1).join('') || '∅'; let t = 0; A.step('Letters with an odd count on the way from the root to each node.', A.arr('parent', P), A.arr('odd letters', M.map(T))); for (let i = 1; i < n; i++) { const D = M.map((q, j) => (j < i ? T(q ^ M[i]) : '')), h = {}; let e = 0; for (let j = 0; j < i; j++) { const x = M[i] ^ M[j], o = !(x & (x - 1)); h[j] = o ? 'ok' : 'bad'; if (o) e++; } t += e; A.step(`Paths from ${i}: ${e} with at most one odd letter.`, A.arr('odd letters', M.map(T), { hl: { [i]: 'cur' } }), A.arr(`odd letters on the path to ${i}`, D, { hl: h }), A.vars({ pairs: t })); } A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Six nodes', '"acaabc"', () => run([-1, 0, 0, 1, 1, 2], 'acaabc'));
""",
        ),
        dict(
            name='Letter parity from the root',
            idea='The parities of a path are the XOR of the masks of its two ends.',
            approach=r"""
**Bit masks.** For every node, bit `c` tells whether letter `c` occurs an odd number of times on the way from the root. On the path `u–v`, the common part cancels out: its parity mask is `mask[u] ^ mask[v]`. A palindrome allows at most one odd letter. So for each node, count earlier nodes with the same mask or a mask that differs in one of the 26 bits.

* Time: **O(26 · n)** — 27 lookups per node.
* Space: **O(n)** — masks and map.
""",
            code=r"""
class PalindromePaths {
    std::vector<int> mask;

public:
    long long countPalindromePaths(const std::vector<int>& parent, const std::string& s) {
        mask.assign(parent.size(), -1);
        mask[0] = 0;
        MyHashMap<int, int> seen;
        long long pairs = 0;
        for (int i = 0; i < std::ssize(mask); ++i) {
            int m = maskOf(i, parent, s);
            pairs += seen.getOrDefault(m, 0);
            for (int bit = 0; bit < 26; ++bit) pairs += seen.getOrDefault(m ^ (1 << bit), 0);
            ++seen[m];
        }
        return pairs;
    }

private:
    int maskOf(int node, const std::vector<int>& parent, const std::string& s) {
        std::stack<int> path;
        for (; mask[node] < 0; node = parent[node]) path.push(node);
        int m = mask[node];
        while (!path.empty()) {
            int next = path.top();
            path.pop();
            m ^= 1 << (s[next] - 'a');
            mask[next] = m;
            node = next;
        }
        return mask[node];
    }
};
""",
            trace=r"""
function run(P, s, X) {
  const n = P.length, N = X.map(([x, y], i) => ({ id: i, label: i, x, y })), E = P.map((p, i) => [p, i, s[i]]).slice(1), M = P.map((_, i) => { let m = 0; for (let v = i; v > 0; v = P[v]) m ^= 1 << s.charCodeAt(v) - 97; return m; }), T = m => [...'abcdefghijklmnopqrstuvwxyz'].filter((_, b) => m >> b & 1).join('') || '∅'; A.step('The letters are on the edges.', A.graph('tree', N, E)); A.step('Letters with an odd count on the way from the root.', A.graph('tree', N, E), A.arr('odd letters by node', M.map(T))); const S = {}; let t = 0; M.forEach((m, i) => { const h = { [i]: 'cur' }; let e = 0; M.slice(0, i).forEach((q, j) => { const x = m ^ q; if (!(x & (x - 1))) { h[j] = 'ok'; e++; } }); t += e; S[T(m)] = (S[T(m)] || 0) + 1; A.step(`Node ${i} with ${T(m)}: ${e} earlier node${e === 1 ? '' : 's'} differ${e === 1 ? 's' : ''} in at most one letter.`, A.graph('tree', N, E, { hl: h }), A.map('nodes by odd letters', S, { hl: T(m) }), A.vars({ pairs: t })); }); A.step(`${t} pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('Six nodes', '"acaabc"', () => run([-1, 0, 0, 1, 1, 2], 'acaabc', [[190, 30], [100, 115], [280, 115], [40, 205], [160, 205], [280, 205]]));
A.scenario('Only one letter', '"aaaa"', () => run([-1, 0, 0, 0], 'aaaa', [[190, 40], [80, 170], [190, 170], [300, 170]]));
""",
        ),
    ],
)
