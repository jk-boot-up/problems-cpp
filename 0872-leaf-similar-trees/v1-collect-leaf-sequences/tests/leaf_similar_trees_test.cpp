#include "../src/leaf_similar_trees.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LeafSimilarTrees solution;

TEST(examples) {
    expectTrue(solution.leafSimilar(TreeNode::of({3, 5, 1, 6, 2, 9, 8, null, null, 7, 4}),
                                    TreeNode::of({3, 5, 1, 6, 7, 4, 2, null, null, null, null, null, null, 9, 8})));
    expectFalse(solution.leafSimilar(TreeNode::of({1, 2, 3}), TreeNode::of({1, 3, 2})));
}
