"""103. Binary Tree Zigzag Level Order Traversal"""

PROBLEM = dict(
    num=103,
    slug='binary-tree-zigzag-level-order-traversal',
    title='Binary Tree Zigzag Level Order Traversal',
    diff='Medium',
    topic='Binary Tree BFS',
    spec=r"""
Return the zigzag level-order traversal: the first level left to right, the next right to left, and so on.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[20,9],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`
""",
    test=r"""
static ZigzagLevelOrder solution;

TEST(example) {
    expectEqual({{3}, {20, 9}, {15, 7}}, solution.zigzagLevelOrder(TreeNode::of({3, 9, 20, null, null, 15, 7})));
}

TEST(fourLevels) {
    expectEqual({{1}, {3, 2}, {4, 5, 6, 7}, {8}}, solution.zigzagLevelOrder(TreeNode::of({1, 2, 3, 4, 5, 6, 7, 8})));
}

TEST(empty) { expectEqual({}, solution.zigzagLevelOrder(nullptr)); }
""",
    versions=[
        dict(
            name='Normal levels, then reverse',
            idea='Collect the levels from left to right and turn every second one around.',
            approach=r"""
**Two steps.** A depth-first search puts each value into the list of its depth. Since left children are visited first, all lists are in normal order. Finally, reverse the lists with an odd depth.

* Time: **O(n)** — each value is stored once and moved at most once.
* Space: **O(n)** — recursion depth up to the height; the lists are the result.
""",
            code=r"""
class ZigzagLevelOrder {
public:
    std::vector<std::vector<int>> zigzagLevelOrder(TreeNode* root) {
        std::vector<std::vector<int>> levels;
        collect(root, 0, levels);
        for (int depth = 1; depth < std::ssize(levels); depth += 2)
            std::reverse(levels[depth].begin(), levels[depth].end());
        return levels;
    }

private:
    void collect(TreeNode* node, int depth, std::vector<std::vector<int>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.emplace_back();
        levels[depth].push_back(node->val);
        collect(node->left, depth + 1, levels);
        collect(node->right, depth + 1, levels);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(V) {
  const R = A.mkTree(V), L = []; const M = () => A.map('levels', Object.fromEntries(L.map((l, i) => [i, l.join(', ')]))); A.step('Collect the values by depth.', A.tree('tree', R)); const f = (x, d) => { if (!x) return; (L[d] ??= []).push(x.val); A.step(`${x.val} belongs to level ${d}.`, A.tree('tree', R, { hl: { [x.id]: 'cur' } }), M()); f(x.left, d + 1); f(x.right, d + 1); }; f(R, 0); for (let d = 1; d < L.length; d += 2) { L[d].reverse(); A.step(`Reverse level ${d}.`, M()); } A.step('Done.', A.arr('Result', L.map(l => `[${l}]`), { noIdx: true }));
}
A.scenario('Four levels', '[1,2,3,4,5,6,7,8]', () => run([1, 2, 3, 4, 5, 6, 7, 8]));
""",
        ),
        dict(
            name='BFS with alternating direction',
            idea='Do a normal level-order traversal, but fill every other level from the right.',
            approach=r"""
**BFS + deque per level.** Process levels as usual. For left-to-right levels append values at the back; for right-to-left levels
add them at the front. Flip the direction after each level.

* Time: **O(n)** — each node is processed once.
* Space: **O(w)** — the widest level.
""",
            code=r"""
class ZigzagLevelOrder {
public:
    std::vector<std::vector<int>> zigzagLevelOrder(TreeNode* root) {
        std::vector<std::vector<int>> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        bool leftToRight = true;
        while (!queue.empty()) {
            std::deque<int> level;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (leftToRight) level.push_back(n->val);
                else level.push_front(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.emplace_back(level.begin(), level.end());
            leftToRight = !leftToRight;
        }
        return out;
    }
};
""",
            trace=r"""
function run(arr) {
  const root = A.mkTree(arr), out = [], hl = {}; let q = [root], ltr = true;
  while (q.length) {
    const vals = q.map(n => n.val); if (!ltr) vals.reverse();
    out.push(vals);
    q.forEach(n => (hl[n.id] = 'cur'));
    A.step(`Level ${out.length}, read ${ltr ? 'left to right' : 'right to left'}: [${vals}].`, A.tree('tree', root, { hl }), A.arr('levels', out.map(l => `[${l}]`), { hl: { [out.length - 1]: 'ok' } }));
    q.forEach(n => (hl[n.id] = 'ok'));
    q = q.flatMap(n => [n.left, n.right].filter(Boolean)); ltr = !ltr;
  }
  A.step(`Zigzag order: ${JSON.stringify(out)}.`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Four levels', '[1,2,3,4,5,6,7,8]', () => run([1, 2, 3, 4, 5, 6, 7, 8]));
""",
        ),
    ],
)
