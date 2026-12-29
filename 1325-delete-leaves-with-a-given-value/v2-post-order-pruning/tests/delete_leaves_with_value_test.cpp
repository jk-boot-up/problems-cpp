#include "../src/delete_leaves_with_value.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static DeleteLeavesWithValue solution;

TEST(examples) {
    expectEqual({1, std::nullopt, 3, std::nullopt, 4},
                TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 2, 3, 2, null, 2, 4}), 2)));
    expectEqual({1, 3, std::nullopt, std::nullopt, 2},
                TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 3, 3, 3, 2}), 3)));
    expectEqual({1}, TreeNode::toList(solution.removeLeafNodes(TreeNode::of({1, 2, null, 2, null, 2}), 2)));
    expectTrue(solution.removeLeafNodes(TreeNode::of({1, 1, 1}), 1) == nullptr);
}
