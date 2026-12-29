"""1028. Recover a Tree From Preorder Traversal"""

PROBLEM = dict(
    num=1028,
    slug='recover-a-tree-from-preorder-traversal',
    title='Recover a Tree From Preorder Traversal',
    diff='Hard',
    topic='Binary Tree DFS',
    spec=r"""
The string lists the nodes of a binary tree in preorder; each value has as many dashes in front of it as its depth. A single child is always a left child. Return the tree.

**Example**
```
"1-2--3--4-5--6--7"    → [1,2,5,3,4,6,7]
"1-2--3---4-5--6---7"  → [1,2,5,3,null,6,null,4,null,7]
```

**Constraints**
* `1 <= nodes <= 1000`
""",
    test=r"""
static RecoverTree solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, 5, 3, 4, 6, 7})),
                TreeNode::toList(solution.recoverFromPreorder("1-2--3--4-5--6--7")));
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, 5, 3, null, 6, null, 4, null, 7})),
                TreeNode::toList(solution.recoverFromPreorder("1-2--3---4-5--6---7")));
    expectEqual(TreeNode::toList(TreeNode::of({1, 401, null, 349, 88, 90})),
                TreeNode::toList(solution.recoverFromPreorder("1-401--349---90--88")));
    expectEqual(TreeNode::toList(TreeNode::of({9})), TreeNode::toList(solution.recoverFromPreorder("9")));
}
""",
    versions=[
        dict(
            name='Recursion with a position',
            idea='A call for depth d reads one node only if exactly d dashes follow.',
            approach=r"""
**Let the recursion hold the path.** The call counts the dashes at the current position without moving on. If the number is not its depth, there is no such child. Otherwise it reads the value and calls itself for the left and the right child.

* Time: **O(n)** — the dashes in front of a node are counted by the calls on the way up, which adds up to the total length for typical inputs; at most O(n · h).
* Space: **O(h)** — recursion depth.
""",
            code=r"""
class RecoverTree {
    std::string s;
    int at = 0;

public:
    TreeNode* recoverFromPreorder(const std::string& traversal) {
        s = traversal;
        at = 0;
        return read(0);
    }

private:
    TreeNode* read(int depth) {
        int dashes = 0;
        while (at + dashes < std::ssize(s) && s[at + dashes] == '-') ++dashes;
        if (dashes != depth || at == std::ssize(s)) return nullptr;
        at += dashes;
        int value = 0;
        while (at < std::ssize(s) && s[at] != '-') value = 10 * value + s[at++] - '0';
        TreeNode* node = new TreeNode(value);
        node->left = read(depth + 1);
        node->right = read(depth + 1);
        return node;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(t) {
  let i = 0, r = null; A.step('A call for depth d expects exactly d dashes.', A.chars('traversal', t)); (function f(d, q, side) { let k = 0; while (t[i + k] === '-') k++; if (k !== d || i === t.length) { A.step(`Depth ${d}: ${i === t.length ? 'the text is finished' : `${k} dash${k === 1 ? '' : 'es'} follow`}, so ${q.val} has no ${side} child.`, A.chars('traversal', t, { hl: { [i]: 'bad' } }), A.tree('tree', r, { hl: { [q.id]: 'cur' } })); return; } const a = i; i += k; let v = ''; while (/\d/.test(t[i] || '')) v += t[i++]; const n = A.node(+v); if (q) q[side] = n; else r = n; A.step(`Depth ${d}: read ${v}${q ? `, the ${side} child of ${q.val}` : ', the root'}.`, A.chars('traversal', t, { range: [a, i - 1] }), A.tree('tree', r, { hl: { [n.id]: 'ok' } })); f(d + 1, n, 'left'); f(d + 1, n, 'right'); })(0, null, ''); A.step('The tree is complete.', A.tree('Result', r));
}
A.scenario('Single children', '"1-2--3---4-5--6"', () => run('1-2--3---4-5--6'));
""",
        ),
        dict(
            name='Stack of the current path',
            idea='The number of dashes says how long the path to the parent is.',
            approach=r"""
**Path as a stack.** For each node, read the dashes and the number. Pop the stack until its size equals the depth; then the top is the parent. The node becomes its left child, or the right one if the left place is taken.

* Time: **O(n)** — each character is read once; each node is pushed and popped at most once.
* Space: **O(h)** — the path, up to the height.
""",
            code=r"""
class RecoverTree {
public:
    TreeNode* recoverFromPreorder(const std::string& traversal) {
        std::deque<TreeNode*> path;
        for (int i = 0; i < std::ssize(traversal);) {
            int depth = 0, value = 0;
            for (; traversal[i] == '-'; ++i) ++depth;
            for (; i < std::ssize(traversal) && traversal[i] != '-'; ++i) value = 10 * value + traversal[i] - '0';
            TreeNode* node = new TreeNode(value);
            while (std::ssize(path) > depth) path.pop_front();
            if (depth > 0) {
                TreeNode* parent = path.front();
                if (parent->left == nullptr) parent->left = node;
                else parent->right = node;
            }
            path.push_front(node);
        }
        return path.back();
    }
};
""",
            trace=r"""
function run(t) {
  const T = [...t.matchAll(/(-*)(\d+)/g)], p = []; let r = null; A.step('Read dashes and numbers. The dashes give the depth.', A.chars('traversal', t)); for (const m of T) { const d = m[1].length, n = A.node(+m[2]), k = p.length; while (p.length > d) p.pop(); let s = 'the root'; if (d) { const q = p.at(-1); if (!q.left) { q.left = n; s = `left child of ${q.val}`; } else { q.right = n; s = `right child of ${q.val}`; } } else r = n; const o = k - p.length; p.push(n); A.step(`${n.val} has depth ${d}: ${o ? `go up ${o} level${o > 1 ? 's' : ''}; it is` : 'it is'} the ${s.replace('the ', '')}.`, A.chars('traversal', t, { range: [m.index, m.index + m[0].length - 1] }), A.tree('tree', r, { hl: { ...Object.fromEntries(p.map(x => [x.id, 'sel'])), [n.id]: 'cur' } }), A.stack('path', p.map(x => x.val))); } A.step('The tree is complete.', A.tree('Result', r));
}
A.scenario('Full tree', '"1-2--3--4-5--6--7"', () => run('1-2--3--4-5--6--7'));
A.scenario('Single children', '"1-2--3---4-5--6---7"', () => run('1-2--3---4-5--6---7'));
""",
        ),
    ],
)
