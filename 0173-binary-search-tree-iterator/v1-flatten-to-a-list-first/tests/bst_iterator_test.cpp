#include "../src/bst_iterator.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

TEST(example) {
    BSTIterator it(TreeNode::of({7, 3, 15, null, null, 9, 20}));
    expectEqual(3, it.next());
    expectEqual(7, it.next());
    expectTrue(it.hasNext());
    expectEqual(9, it.next());
    expectEqual(15, it.next());
    expectEqual(20, it.next());
    expectFalse(it.hasNext());
}

TEST(single) {
    BSTIterator it(TreeNode::of({1}));
    expectEqual(1, it.next());
    expectFalse(it.hasNext());
}
