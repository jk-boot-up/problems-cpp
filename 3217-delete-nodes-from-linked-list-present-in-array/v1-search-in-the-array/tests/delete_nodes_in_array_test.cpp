#include "../src/delete_nodes_in_array.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static DeleteNodesInArray solution;

TEST(examples) {
    expectEqual({4, 5}, ListNode::toArray(solution.modifiedList({1, 2, 3}, ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({2, 2, 2}, ListNode::toArray(solution.modifiedList({1}, ListNode::of({1, 2, 1, 2, 1, 2}))));
    expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.modifiedList({5}, ListNode::of({1, 2, 3, 4}))));
}
