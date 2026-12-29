#include "../src/recover_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static RecoverTree solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, 5, 3, 4, 6, 7})),
                TreeNode::toList(solution.recoverFromPreorder("1-2--3--4-5--6--7")));
    expectEqual(TreeNode::toList(TreeNode::of({1, 2, 5, 3, null, 6, null, 4, null, 7})),
                TreeNode::toList(solution.recoverFromPreorder("1-2--3---4-5--6---7")));
    expectEqual(TreeNode::toList(TreeNode::of({1, 401, null, 349, 88, 90})),
                TreeNode::toList(solution.recoverFromPreorder("1-401--349---90--88")));
    expectEqual(TreeNode::toList(TreeNode::of({9})), TreeNode::toList(solution.recoverFromPreorder("9")));
}
