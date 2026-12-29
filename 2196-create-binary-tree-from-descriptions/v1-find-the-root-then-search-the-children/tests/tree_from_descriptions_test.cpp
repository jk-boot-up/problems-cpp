#include "../src/tree_from_descriptions.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static TreeFromDescriptions solution;

TEST(examples) {
    expectEqual(
        TreeNode::toList(TreeNode::of({50, 20, 80, 15, 17, 19})),
        TreeNode::toList(solution.createBinaryTree({{20, 15, 1}, {20, 17, 0}, {50, 20, 1}, {50, 80, 0}, {80, 19, 1}})));
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, null, null, 3, 4})),
                TreeNode::toList(solution.createBinaryTree({{1, 2, 1}, {2, 3, 0}, {3, 4, 1}})));
}
