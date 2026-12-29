#include "../src/bst_to_greater_tree.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static BSTToGreaterTree solution;

TEST(examples) {
    expectEqual({30, 36, 21, 36, 35, 26, 15, std::nullopt, std::nullopt, std::nullopt, 33, std::nullopt, std::nullopt,
                 std::nullopt, 8},
                TreeNode::toList(solution.convertBST(
                    TreeNode::of({4, 1, 6, 0, 2, 5, 7, null, null, null, 3, null, null, null, 8}))));
    expectEqual({1, std::nullopt, 1}, TreeNode::toList(solution.convertBST(TreeNode::of({0, null, 1}))));
    expectTrue(solution.convertBST(nullptr) == nullptr);
}
