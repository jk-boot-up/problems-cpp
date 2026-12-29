#include "../src/merge_two_binary_trees.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static MergeTwoBinaryTrees solution;

TEST(examples) {
    expectEqual(
        {3, 4, 5, 5, 4, std::nullopt, 7},
        TreeNode::toList(solution.mergeTrees(TreeNode::of({1, 3, 2, 5}), TreeNode::of({2, 1, 3, null, 4, null, 7}))));
    expectEqual({2, 2}, TreeNode::toList(solution.mergeTrees(TreeNode::of({1}), TreeNode::of({1, 2}))));
}
