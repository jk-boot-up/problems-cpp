"""108. Convert Sorted Array to Binary Search Tree"""

PROBLEM = dict(
    num=108,
    slug='convert-sorted-array-to-binary-search-tree',
    title='Convert Sorted Array to Binary Search Tree',
    diff='Easy',
    topic='Divide & Conquer',
    spec=r"""
Given a strictly increasing array `nums`, build a **height-balanced** BST (the depths of the two subtrees of every node differ by at
most one). Any valid answer is accepted.

**Example**
```
Input:  nums = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]   (one possible answer)
```

**Constraints**
* `1 <= nums.length <= 10^4`; strictly increasing.
""",
    test=r"""
static SortedArrayToBST solution;

static int height(TreeNode* n) {
    if (n == nullptr) return 0;
    int l = height(n->left), r = height(n->right);
    if (l < 0 || r < 0 || std::abs(l - r) > 1) return -1;
    return 1 + std::max(l, r);
}

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

TEST(balancedAndSorted) {
    std::vector<int> nums = {-10, -3, 0, 5, 9};
    TreeNode* root = solution.sortedArrayToBST(nums);
    expectTrue(height(root) > 0);
    std::vector<int> values;
    inorder(root, values);
    expectEqual({-10, -3, 0, 5, 9}, values);
}

TEST(large) {
    std::vector<int> nums(1000);
    for (int i = 0; i < std::ssize(nums); ++i) nums[i] = i;
    expectEqual(10, height(solution.sortedArrayToBST(nums)));
}
""",
    versions=[
        dict(
            name='Middle element as root',
            idea='The middle element becomes the root; the left and right halves become balanced subtrees.',
            approach=r"""
**Divide and conquer.** `build(lo, hi)`: the middle index `mid = (lo + hi) / 2` is the root; build the left subtree from `lo..mid-1`
and the right from `mid+1..hi`. Halving keeps the tree balanced.

* Time: **O(n)** — each element becomes exactly one node.
* Space: **O(log n)** — the recursion depth.
""",
            code=r"""
class SortedArrayToBST {
public:
    TreeNode* sortedArrayToBST(const std::vector<int>& nums) {
        return build(nums, 0, static_cast<int>(nums.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& nums, int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = lo + (hi - lo) / 2;
        return new TreeNode(nums[mid], build(nums, lo, mid - 1), build(nums, mid + 1, hi));
    }
};
""",
            trace=r"""
function run(nums) {
  let root = null;
  A.step('The middle value becomes the root, so both sides get the same number of values (or one fewer).', A.arr('nums', nums));
  (function build(lo, hi, attach) {
    if (lo > hi) return;
    const mid = (lo + hi) >> 1, node = A.node(nums[mid]);
    if (!root) root = node; attach(node);
    A.step(`Range ${lo}..${hi}: the middle is ${nums[mid]}. Its left half becomes the left subtree, its right half the right subtree.`, A.arr('nums', nums, { range: [lo, hi], hl: { [mid]: 'cur' } }), A.tree('BST', root, { hl: { [node.id]: 'cur' } }));
    build(lo, mid - 1, c => (node.left = c)); build(mid + 1, hi, c => (node.right = c));
  })(0, nums.length - 1, () => {});
  A.step('The tree is height-balanced, and its in-order traversal is the sorted array.', A.tree('BST', root));
}
A.scenario('Five values', 'nums = [-10,-3,0,5,9]', () => run([-10, -3, 0, 5, 9]));
A.scenario('Seven values', 'nums = [1..7]', () => run([1, 2, 3, 4, 5, 6, 7]));
""",
        ),
        dict(
            name='Queue of ranges',
            idea='Create the tree level by level without recursion.',
            approach=r"""
**Iterative.** Each queue entry holds a node and the two borders of its range. The node gets the middle value; non-empty halves become new children with their own ranges.

* Time: **O(n)** — one step per node.
* Space: **O(n)** — the queue can hold half of all nodes.
""",
            code=r"""
class SortedArrayToBST {
    struct Part {
        TreeNode* node;
        int from;
        int to;
    };

public:
    TreeNode* sortedArrayToBST(const std::vector<int>& nums) {
        if (std::ssize(nums) == 0) return nullptr;
        TreeNode* root = new TreeNode(0);
        std::queue<Part> queue;
        queue.push(Part{root, 0, static_cast<int>(nums.size()) - 1});
        while (!queue.empty()) {
            Part part = std::move(queue.front());
            queue.pop();
            int middle = (part.from + part.to) / 2;
            part.node->val = nums[middle];
            if (part.from < middle) {
                part.node->left = new TreeNode(0);
                queue.push(Part{part.node->left, part.from, middle - 1});
            }
            if (middle < part.to) {
                part.node->right = new TreeNode(0);
                queue.push(Part{part.node->right, middle + 1, part.to});
            }
        }
        return root;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const R = A.node('?'), Q = [[R, 0, a.length - 1]]; const V = (h, r, m) => [A.arr('nums', a, { ...(r ? { range: r } : {}), hl: m === undefined ? {} : { [m]: 'cur' } }), A.tree('tree', R, { hl: h }), A.arr('waiting ranges', Q.map(q => `${q[1]}–${q[2]}`), { noIdx: true })]; A.step('An empty root stands for the whole array.', V({})); while (Q.length) { const [x, f, t] = Q.shift(), m = (f + t) >> 1; x.val = a[m]; const k = []; if (f < m) { x.left = A.node('?'); Q.push([x.left, f, m - 1]); k.push('left'); } if (m < t) { x.right = A.node('?'); Q.push([x.right, m + 1, t]); k.push('right'); } A.step(`${f} to ${t}: fill in ${a[m]}${k.length ? `, open ${k.join(' and ')}` : ', a leaf'}.`, V({ [x.id]: 'ok' }, [f, t], m)); } A.step('No range is left.', A.tree('Result', R));
}
A.scenario('Five values', '[-10,-3,0,5,9]', () => run([-10, -3, 0, 5, 9]));
A.scenario('Seven values', '[1,2,3,4,5,6,7]', () => run([1, 2, 3, 4, 5, 6, 7]));
""",
        ),
    ],
)
