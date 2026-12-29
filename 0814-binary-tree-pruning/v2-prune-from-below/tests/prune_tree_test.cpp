#include "../src/prune_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static PruneTree solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 0, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, null, 0, 0, 1}))));
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 1, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, 0, 1, 0, 0, 0, 1}))));
    expectEqual(TreeNode::toList(TreeNode::of({1, 1, 0, 1, 1, null, 1})),
                TreeNode::toList(solution.pruneTree(TreeNode::of({1, 1, 0, 1, 1, 0, 1, 0}))));
    expectTrue(solution.pruneTree(TreeNode::of({0, 0, 0})) == nullptr);
}
