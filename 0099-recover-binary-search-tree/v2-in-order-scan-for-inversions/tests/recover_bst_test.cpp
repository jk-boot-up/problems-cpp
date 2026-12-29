#include "../src/recover_bst.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static RecoverBST solution;

TEST(examples) {
    TreeNode* a = TreeNode::of({1, 3, null, null, 2});
    solution.recoverTree(a);
    expectEqual({3, 1, std::nullopt, std::nullopt, 2}, TreeNode::toList(a));
    TreeNode* b = TreeNode::of({3, 1, 4, null, null, 2});
    solution.recoverTree(b);
    expectEqual({2, 1, 4, std::nullopt, std::nullopt, 3}, TreeNode::toList(b));
}
