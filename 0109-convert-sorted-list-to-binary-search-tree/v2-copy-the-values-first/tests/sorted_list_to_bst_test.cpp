#include "../src/sorted_list_to_bst.hpp"

#include <algorithm>
#include <vector>

#include "../src/list_node.hpp"
#include "../src/tree_node.hpp"
#include "check.hpp"

static SortedListToBST solution;

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

static int height(TreeNode* n) { return n == nullptr ? 0 : 1 + std::max(height(n->left), height(n->right)); }

TEST(balancedAndSorted) {
    TreeNode* root = solution.sortedListToBST(ListNode::of({-10, -3, 0, 5, 9}));
    std::vector<int> values;
    inorder(root, values);
    expectEqual({-10, -3, 0, 5, 9}, values);
    expectEqual(3, height(root));
    expectTrue(solution.sortedListToBST(nullptr) == nullptr);
}
