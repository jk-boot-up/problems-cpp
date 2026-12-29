#include "../src/path_sum_iii.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

TEST(examples) {
    expectEqual(3, PathSumIII().pathSum(TreeNode::of({10, 5, -3, 3, 2, null, 11, 3, -2, null, 1}), 8));
    expectEqual(3, PathSumIII().pathSum(TreeNode::of({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, 5, 1}), 22));
}

TEST(largeValues) {
    expectEqual(0, PathSumIII().pathSum(TreeNode::of({1000000000, 1000000000, null, 294967296, null, 1000000000, null,
                                                      1000000000, null, 1000000000}),
                                        0));
}
