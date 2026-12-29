#include "../src/maximum_path_sum.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumPathSum solution;

TEST(small) { expectEqual(6, solution.maxPathSum(TreeNode::of({1, 2, 3}))); }

TEST(avoidsRoot) { expectEqual(42, solution.maxPathSum(TreeNode::of({-10, 9, 20, null, null, 15, 7}))); }

TEST(allNegative) {
    expectEqual(-3, solution.maxPathSum(TreeNode::of({-3})));
    expectEqual(-1, solution.maxPathSum(TreeNode::of({-2, -1})));
}
