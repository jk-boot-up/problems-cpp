"""2096. Step-By-Step Directions From a Binary Tree Node to Another"""

PROBLEM = dict(
    num=2096,
    slug='step-by-step-directions-from-a-binary-tree-node-to-another',
    title='Step-By-Step Directions From a Binary Tree Node to Another',
    diff='Medium',
    topic='Binary Tree DFS',
    spec=r"""
Return the shortest way from the node `startValue` to the node `destValue` as a string of `L` (left child), `R` (right child) and `U` (parent). All values are different.

**Example**
```
[5,1,2,3,null,6,4], 3 → 6 : "UURL"
[2,1], 2 → 1              : "L"
```

**Constraints**
* `2 <= n <= 10^5`
""",
    test=r"""
static TreeDirections solution;

TEST(examples) {
    expectEqual("UURL", solution.getDirections(TreeNode::of({5, 1, 2, 3, null, 6, 4}), 3, 6));
    expectEqual("L", solution.getDirections(TreeNode::of({2, 1}), 2, 1));
    expectEqual("U", solution.getDirections(TreeNode::of({2, 1}), 1, 2));
    expectEqual("UR", solution.getDirections(TreeNode::of({1, 2, 3}), 2, 3));
}
""",
    versions=[
        dict(
            name='Search with parent links',
            idea="Store each node's parent and run a breadth-first search in all three directions.",
            approach=r"""
**Tree as a graph.** From the start node one can move to the left child, the right child, or the parent. The search remembers for every reached node the previous one and the letter, and the way is read backwards.

* Time: **O(n)** — one pass for the parents, one search.
* Space: **O(n)** — parents, marks and queue.
""",
            code=r"""
class TreeDirections {
public:
    std::string getDirections(TreeNode* root, int startValue, int destValue) {
        MyHashMap<TreeNode*, TreeNode*> parent;
        TreeNode* start = link(root, nullptr, parent, startValue);
        MyHashMap<TreeNode*, TreeNode*> from;
        MyHashMap<TreeNode*, char> letter;
        std::queue<TreeNode*> queue;
        queue.push(start);
        from[start] = start;
        while (true) {
            TreeNode* n = queue.front();
            queue.pop();
            if (n->val == destValue) {
                std::string way;
                for (; n != start; n = from.at(n)) way += letter.at(n);
                std::reverse(way.begin(), way.end());
                return way;
            }
            std::vector<TreeNode*> next = {n->left, n->right, parent.getOrDefault(n, nullptr)};
            for (int i = 0; i < 3; ++i) {
                if (next[i] == nullptr || from.contains(next[i])) continue;
                from[next[i]] = n;
                letter[next[i]] = std::string("LRU")[i];
                queue.push(next[i]);
            }
        }
    }

private:
    TreeNode* link(TreeNode* node, TreeNode* up, MyHashMap<TreeNode*, TreeNode*>& parent, int value) {
        if (node == nullptr) return nullptr;
        parent[node] = up;
        TreeNode* l = link(node->left, node, parent, value);
        TreeNode* r = link(node->right, node, parent, value);
        return node->val == value ? node : l != nullptr ? l : r;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(v, s, d) {
  const r = A.mkTree(v), P = {}; let S; (function f(n, p) { if (!n) return; P[n.id] = p; if (n.val === s) S = n; f(n.left, n); f(n.right, n); })(r, null); const W = { [S.id]: '' }; let Q = [S]; const hl = { [S.id]: 'cur' }; A.step(`Search from ${s} in all directions, also upwards.`, A.tree('tree', r, { hl })); while (Q.length) { const N = []; for (const n of Q) for (const [m, c] of [[n.left, 'L'], [n.right, 'R'], [P[n.id], 'U']]) if (m && W[m.id] === undefined) { W[m.id] = W[n.id] + c; N.push(m); } Object.keys(hl).forEach(k => (hl[k] = 'sel')); N.forEach(n => (hl[n.id] = n.val === d ? 'ok' : 'cur')); if (!N.length) break; A.step(`Next nodes: ${N.map(n => `${n.val} by "${W[n.id]}"`).join(', ')}.`, A.tree('tree', r, { hl })); const e = N.find(n => n.val === d); if (e) { A.step(`${d} is reached.`, A.text('Result', W[e.id], 'ok')); return; } Q = N; }
}
A.scenario('Different sides', 'from 3 to 6', () => run([5, 1, 2, 3, null, 6, 4], 3, 6));
""",
        ),
        dict(
            name='Cut the common beginning',
            idea='Find the ways from the root to both nodes, drop their common part, and go up for the rest of the first.',
            approach=r"""
**Paths from the root.** A search records the letters on the way down to each node. As long as both paths agree, they share the same ancestors; the first difference is right below the lowest common ancestor. Replace the rest of the start path by `U`s and append the rest of the other.

* Time: **O(n)** — two searches.
* Space: **O(n)** — paths and recursion.
""",
            code=r"""
class TreeDirections {
public:
    std::string getDirections(TreeNode* root, int startValue, int destValue) {
        std::string start;
        std::string dest;
        find(root, startValue, start);
        find(root, destValue, dest);
        int common = 0;
        while (common < std::ssize(start) && common < std::ssize(dest) && start[common] == dest[common]) ++common;
        return std::string(std::ssize(start) - common, 'U') + dest.substr(common);
    }

private:
    bool find(TreeNode* node, int value, std::string& path) {
        if (node == nullptr) return false;
        if (node->val == value) return true;
        path += 'L';
        if (find(node->left, value, path)) return true;
        path[std::ssize(path) - 1] = 'R';
        if (find(node->right, value, path)) return true;
        path.pop_back();
        return false;
    }
};
""",
            trace=r"""
function run(v, s, d) {
  const r = A.mkTree(v), F = (n, x) => { if (!n) return null; if (n.val === x) return [[n], '']; for (const [k, c] of [['left', 'L'], ['right', 'R']]) { const q = F(n[k], x); if (q) return [[n, ...q[0]], c + q[1]]; } return null; }; const a = F(r, s), b = F(r, d), H = (p, c) => Object.fromEntries(p.map(n => [n.id, c])); A.step(`Go from ${s} to ${d}.`, A.tree('tree', r, { hl: { [a[0].at(-1).id]: 'cur', [b[0].at(-1).id]: 'ok' } })); A.step(`From the root to ${s}: "${a[1]}".`, A.tree('tree', r, { hl: H(a[0], 'cur') })); A.step(`From the root to ${d}: "${b[1]}".`, A.tree('tree', r, { hl: H(b[0], 'ok') })); let c = 0; while (c < a[1].length && c < b[1].length && a[1][c] === b[1][c]) c++; A.step(`The first ${c} letter${c === 1 ? ' is' : 's are'} equal: the ways part at ${a[0][c].val}.`, A.chars('to start', a[1] || '–', { hl: Object.fromEntries([...Array(c).keys()].map(i => [i, 'sel'])) }), A.chars('to destination', b[1] || '–', { hl: Object.fromEntries([...Array(c).keys()].map(i => [i, 'sel'])) }), A.tree('tree', r, { hl: { [a[0][c].id]: 'alt' } })); const u = 'U'.repeat(a[1].length - c), o = u + b[1].slice(c); A.step(`Go up ${u.length} time${u.length === 1 ? '' : 's'}, then "${b[1].slice(c)}".`, A.tree('tree', r, { hl: { ...H(a[0].slice(c), 'cur'), ...H(b[0].slice(c), 'ok') } })); A.step(`Way: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Different sides', 'from 3 to 6', () => run([5, 1, 2, 3, null, 6, 4], 3, 6));
A.scenario('Same side', 'from 7 to 5', () => run([1, 2, 3, 4, 5, null, null, 6, 7], 7, 5));
""",
        ),
    ],
)
