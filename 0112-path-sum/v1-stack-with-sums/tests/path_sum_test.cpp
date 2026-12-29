#include "../src/path_sum.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static PathSum solution;

TEST(found) {
    expectTrue(solution.hasPathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1}), 22));
}

TEST(notFound) { expectFalse(solution.hasPathSum(TreeNode::of({1, 2, 3}), 5)); }

TEST(empty) { expectFalse(solution.hasPathSum(nullptr, 0)); }
