#include "../src/path_sum_ii.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static PathSumII solution;

TEST(example) {
    expectEqual({{5, 4, 11, 2}, {5, 8, 4, 5}},
                solution.pathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1}), 22));
}

TEST(none) { expectEqual({}, solution.pathSum(TreeNode::of({1, 2, 3}), 5)); }
