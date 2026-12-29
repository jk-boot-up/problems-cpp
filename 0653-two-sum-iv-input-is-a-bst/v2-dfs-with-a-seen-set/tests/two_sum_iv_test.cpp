#include "../src/two_sum_iv.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static TwoSumIV solution;

TEST(examples) {
    expectTrue(solution.findTarget(TreeNode::of({5, 3, 6, 2, 4, null, 7}), 9));
    expectFalse(solution.findTarget(TreeNode::of({5, 3, 6, 2, 4, null, 7}), 28));
    expectFalse(solution.findTarget(TreeNode::of({1}), 2));
}
