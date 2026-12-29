#include "../src/rotate_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static RotateList solution;

TEST(byTwo) { expectEqual({4, 5, 1, 2, 3}, ListNode::toArray(solution.rotateRight(ListNode::of({1, 2, 3, 4, 5}), 2))); }

TEST(kLargerThanLength) { expectEqual({2, 0, 1}, ListNode::toArray(solution.rotateRight(ListNode::of({0, 1, 2}), 4))); }

TEST(empty) { expectTrue(solution.rotateRight(nullptr, 3) == nullptr); }
