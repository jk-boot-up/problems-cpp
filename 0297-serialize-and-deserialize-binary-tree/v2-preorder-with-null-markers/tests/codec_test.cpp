#include "../src/codec.hpp"

#include <string>

#include "../src/tree_node.hpp"
#include "check.hpp"

static Codec codec;

TEST(roundTrip) {
    TreeNode* root = TreeNode::of({1, 2, 3, null, null, 4, 5});
    std::string s = codec.serialize(root);
    expectEqual("1,2,#,#,3,4,#,#,5,#,#", s);
    expectEqual(TreeNode::toList(root), TreeNode::toList(codec.deserialize(s)));
}

TEST(empty) { expectTrue(codec.deserialize(codec.serialize(nullptr)) == nullptr); }

TEST(negatives) {
    TreeNode* root = TreeNode::of({-1, null, -2, -3});
    expectEqual(TreeNode::toList(root), TreeNode::toList(codec.deserialize(codec.serialize(root))));
}
