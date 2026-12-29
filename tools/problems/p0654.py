"""654. Maximum Binary Tree"""

PROBLEM = dict(
    num=654,
    slug='maximum-binary-tree',
    title='Maximum Binary Tree',
    diff='Medium',
    topic='Stack',
    spec=r"""
Build the **maximum binary tree** of distinct `nums`: the root is the maximum; its left subtree is built from the part before it and its right
subtree from the part after it, recursively.

**Example**
```
[3,2,1,6,0,5] → [6,3,5,null,2,0,null,null,1]
```

**Constraints**
* `1 <= nums.length <= 1000`; values are distinct.
""",
    test=r"""
static MaximumBinaryTree solution;

TEST(examples) {
    expectEqual({6, 3, 5, std::nullopt, 2, 0, std::nullopt, std::nullopt, 1},
                TreeNode::toList(solution.constructMaximumBinaryTree({3, 2, 1, 6, 0, 5})));
    expectEqual({3, std::nullopt, 2, std::nullopt, 1},
                TreeNode::toList(solution.constructMaximumBinaryTree({3, 2, 1})));
}
""",
    versions=[
        dict(
            name='Search the maximum of each part',
            idea='The largest number is the root; both sides are built in the same way.',
            approach=r"""
**Direct translation.** Each call searches its part of the array for the maximum. Sorted numbers produce a chain, where every search is as long as possible.

* Time: **O(n²)** — worst case; O(n log n) if the parts are about equal.
* Space: **O(n)** — recursion depth in the worst case.
""",
            code=r"""
class MaximumBinaryTree {
public:
    TreeNode* constructMaximumBinaryTree(const std::vector<int>& nums) {
        return build(nums, 0, static_cast<int>(nums.size()));
    }

private:
    TreeNode* build(const std::vector<int>& nums, int from, int to) {
        if (from == to) return nullptr;
        int top = from;
        for (int i = from; i < to; ++i)
            if (nums[i] > nums[top]) top = i;
        TreeNode* node = new TreeNode(nums[top]);
        node->left = build(nums, from, top);
        node->right = build(nums, top + 1, to);
        return node;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const N = { r: null }; A.step('The largest number becomes the root.', A.arr('nums', a)); const f = (l, h, set) => { if (l === h) return; let t = l; for (let i = l; i < h; i++) if (a[i] > a[t]) t = i; const x = A.node(a[t]); set(x); A.step(`Part ${l} to ${h - 1}: ${a[t]} is the largest.`, A.arr('nums', a, { range: [l, h - 1], hl: { [t]: 'ok' } }), A.tree('tree', N.r, { hl: { [x.id]: 'ok' } })); f(l, t, y => (x.left = y)); f(t + 1, h, y => (x.right = y)); }; f(0, a.length, x => (N.r = x)); A.step('Done.', A.tree('Result', N.r));
}
A.scenario('Six numbers', '[3,2,1,6,0,5]', () => run([3, 2, 1, 6, 0, 5]));
A.scenario('Decreasing numbers', '[3,2,1]', () => run([3, 2, 1]));
""",
        ),
        dict(
            name='Monotonic stack',
            idea='A decreasing stack builds the tree in one pass: each new value adopts the smaller values it pops as its left subtree.',
            approach=r"""
**Decreasing stack of nodes.** For each value create a node; pop every smaller node, the last one popped becoming its left child; if the
stack is not empty, the new node becomes the right child of the top. The bottom of the stack is the root.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MaximumBinaryTree {
public:
    TreeNode* constructMaximumBinaryTree(const std::vector<int>& nums) {
        std::deque<TreeNode*> stack;
        for (int x : nums) {
            TreeNode* node = new TreeNode(x);
            while (!stack.empty() && stack.front()->val < x) {
                node->left = stack.front();
                stack.pop_front();
            }
            if (!stack.empty()) stack.front()->right = node;
            stack.push_front(node);
        }
        return stack.back();
    }
};
""",
            trace=r"""
function run(nums) {
  const st = [];
  nums.forEach((x, i) => {
    const node = A.node(x); let popped = null;
    while (st.length && st[st.length - 1].val < x) popped = st.pop();
    if (popped) node.left = popped;
    if (st.length) st[st.length - 1].right = node;
    st.push(node);
    A.step(`${x}: ${popped ? `smaller nodes are popped; the last one (${popped.val}) becomes its left child. ` : ''}${st.length > 1 ? `It is the right child of ${st[st.length - 2].val}.` : 'It is the current root.'}`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.tree('tree so far', st[0], { hl: { [node.id]: 'cur' } }), A.stack('stack', st.map(n => n.val)));
  });
  A.step('The bottom of the stack is the root.', A.tree('maximum binary tree', st[0]));
}
A.scenario('Classic', 'nums = [3,2,1,6,0,5]', () => run([3, 2, 1, 6, 0, 5]));
""",
        ),
    ],
)
