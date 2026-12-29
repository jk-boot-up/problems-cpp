#include "../src/full_binary_trees.hpp"

#include <iterator>

#include "../src/tree_node.hpp"
#include "check.hpp"

static FullBinaryTrees solution;

TEST(examples) {
    expectEqual(5, std::ssize(solution.allPossibleFBT(7)));
    expectEqual(1, std::ssize(solution.allPossibleFBT(3)));
    expectEqual(TreeNode::toList(TreeNode::of({0, 0, 0})), TreeNode::toList(solution.allPossibleFBT(3)[0]));
    expectEqual(0, std::ssize(solution.allPossibleFBT(4)));
    expectEqual(1, std::ssize(solution.allPossibleFBT(1)));
    expectEqual(429, std::ssize(solution.allPossibleFBT(15)));
}
