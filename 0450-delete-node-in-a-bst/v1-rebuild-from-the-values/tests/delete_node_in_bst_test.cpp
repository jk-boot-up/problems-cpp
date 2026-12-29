#include "../src/delete_node_in_bst.hpp"

#include <optional>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static DeleteNodeInBST solution;

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

static std::vector<int> afterDelete(int key, const std::vector<std::optional<int>>& tree) {
    std::vector<int> out;
    inorder(solution.deleteNode(TreeNode::of(tree), key), out);
    return out;
}

TEST(twoChildren) { expectEqual({2, 4, 5, 6, 7}, afterDelete(3, {5, 3, 6, 2, 4, null, 7})); }

TEST(leafRootAndMissing) {
    expectEqual({2, 3, 4, 5, 6}, afterDelete(7, {5, 3, 6, 2, 4, null, 7}));
    expectEqual({2, 3, 4, 6, 7}, afterDelete(5, {5, 3, 6, 2, 4, null, 7}));
    expectEqual({2, 3, 4, 5, 6, 7}, afterDelete(0, {5, 3, 6, 2, 4, null, 7}));
}
