#include "../src/sum_of_left_leaves.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SumOfLeftLeaves solution;

TEST(examples) {
    expectEqual(24, solution.sumOfLeftLeaves(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual(0, solution.sumOfLeftLeaves(TreeNode::of({1})));
    expectEqual(4, solution.sumOfLeftLeaves(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual(0, solution.sumOfLeftLeaves(TreeNode::of({1, null, 2})));
}
