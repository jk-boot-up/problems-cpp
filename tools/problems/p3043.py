"""3043. Find the Length of the Longest Common Prefix"""

PROBLEM = dict(
    num=3043,
    slug='find-the-length-of-the-longest-common-prefix',
    title='Find the Length of the Longest Common Prefix',
    diff='Medium',
    topic='Trie',
    spec=r"""
Return the length of the longest common prefix (in digits) between any number of `arr1` and any number of `arr2`, or 0 if there is none.

**Example**
```
arr1 = [1,10,100], arr2 = [1000]  → 3
arr1 = [1,2,3],    arr2 = [4,4,4] → 0
```

**Constraints**
* up to `5 * 10^4` numbers in each array, values up to `10^8`
""",
    test=r"""
static LongestCommonPrefixOfNumbers solution;

TEST(examples) {
    expectEqual(3, solution.longestCommonPrefix({1, 10, 100}, {1000}));
    expectEqual(0, solution.longestCommonPrefix({1, 2, 3}, {4, 4, 4}));
    expectEqual(4, solution.longestCommonPrefix({5655359, 13}, {56554, 1}));
}
""",
    versions=[
        dict(
            name='Set of all prefixes',
            idea='Store every prefix of the first array in a hash set and shorten each number of the second until it is found.',
            approach=r"""
**Chop digits.** Dividing by 10 removes the last digit, so all prefixes of a number are easy to list. Add those of `arr1` to a set. For each number of `arr2`, divide until the
remaining number is in the set; its digit count is a candidate.

* Time: **O((m + n) · D)** — `D` digits per number.
* Space: **O(m · D)** — the set.
""",
            code=r"""
class LongestCommonPrefixOfNumbers {
public:
    int longestCommonPrefix(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        MyHashSet<int> prefixes;
        for (int x : arr1)
            for (; x > 0; x /= 10) prefixes.insert(x);
        int longest = 0;
        for (int y : arr2) {
            while (y > longest && !prefixes.contains(y)) y /= 10;
            longest = std::max(longest, y > 0 && prefixes.contains(y) ? y : 0);
        }
        return longest == 0 ? 0 : static_cast<int>(std::to_string(longest).size());
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, b) {
  const S = new Set(); A.step('Collect every prefix of the first array.', A.arr('arr1', a)); a.forEach((x, i) => { for (let y = x; y; y = Math.floor(y / 10)) S.add(y); A.step(`${x} adds its prefixes.`, A.arr('arr1', a, { hl: { [i]: 'cur' } }), A.hashTable('prefixes', S)); });
  let best = 0; b.forEach((y0, i) => { let y = y0; const tried = []; while (y && !S.has(y)) { tried.push(y); y = Math.floor(y / 10); } const l = y ? String(y).length : 0; best = Math.max(best, l); A.step(`${y0}: ${tried.length ? `${tried.join(', ')} not found; ` : ''}${y ? `${y} is a known prefix` : 'nothing matches'}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.vars({ best })); });
  A.step(`Longest common prefix: ${best} digits.`, A.text('Result', best, 'ok'));
}
A.scenario('Shared start', '[5655,13] and [56554,1]', () => run([5655, 13], [56554, 1]));
""",
        ),
        dict(
            name='Trie of digits',
            idea='Put all numbers of the first array in a digit trie, then walk every number of the second as deep as it goes.',
            approach=r"""
**Share the prefixes.** Every node of the trie is a prefix of some number in `arr1`. Walking a number of `arr2` down the trie stops exactly at the end of its longest prefix found
there; the greatest depth is the answer.

* Time: **O((m + n) · D)** — `D` is at most 9 digits.
* Space: **O(m · D)** — the trie nodes.
""",
            code=r"""
class LongestCommonPrefixOfNumbers {
    struct Node {
        std::array<std::unique_ptr<Node>, 10> next;
    };

public:
    int longestCommonPrefix(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        Node root;
        for (int x : arr1) {
            Node* at = &root;
            for (char c : std::to_string(x)) {
                std::unique_ptr<Node>& next = at->next[c - '0'];
                if (next == nullptr) next = std::make_unique<Node>();
                at = next.get();
            }
        }
        int best = 0;
        for (int y : arr2) {
            Node* at = &root;
            int depth = 0;
            for (char c : std::to_string(y)) {
                at = at->next[c - '0'].get();
                if (at == nullptr) break;
                ++depth;
            }
            best = std::max(best, depth);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, b) {
  const nodes = [{ id: 'root', x: 260, y: 30 }], ed = [], kids = {}; const add = p => { if (kids[p]) return; kids[p] = 1; nodes.push({ id: p, label: p.at(-1), x: 0, y: 30 + p.length * 62 }); ed.push([p.slice(0, -1) || 'root', p]); const L = {}; nodes.slice(1).sort((u, v) => u.id < v.id ? -1 : 1).forEach(n => { const l = n.id.length; L[l] = (L[l] || 0) + 1; n.x = L[l] * 80 + 60; }); };
  A.step('Build a tree of digits from the first array.', A.arr('arr1', a), A.arr('arr2', b));
  a.forEach((x, i) => { const s = String(x); for (let k = 1; k <= s.length; k++) add(s.slice(0, k)); A.step(`Insert ${x}.`, A.arr('arr1', a, { hl: { [i]: 'cur' } }), A.graph('trie', nodes, ed, { hl: Object.fromEntries([...s].map((_, k) => [s.slice(0, k + 1), 'cur'])) })); });
  let best = 0; b.forEach((y, i) => { const s = String(y); let d = 0; while (d < s.length && kids[s.slice(0, d + 1)]) d++; best = Math.max(best, d); A.step(`${y} follows the tree for ${d} digit${d === 1 ? '' : 's'}${d ? `: ${s.slice(0, d)}` : ''}.`, A.arr('arr2', b, { hl: { [i]: 'cur' } }), A.graph('trie', nodes, ed, { hl: Object.fromEntries([...s].slice(0, d).map((_, k) => [s.slice(0, k + 1), 'ok'])) }), A.vars({ best })); });
  A.step(`Longest common prefix: ${best} digit${best === 1 ? '' : 's'}.`, A.text('Result', best, 'ok'));
}
A.scenario('Shared start', '[5655,13] and [56554,1]', () => run([5655, 13], [56554, 1]));
A.scenario('Nothing in common', '[1,2,3] and [4]', () => run([1, 2, 3], [4]));
""",
        ),
    ],
)
