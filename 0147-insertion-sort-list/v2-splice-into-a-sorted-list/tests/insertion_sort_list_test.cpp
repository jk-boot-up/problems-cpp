#include "../src/insertion_sort_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static InsertionSortList solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.insertionSortList(ListNode::of({4, 2, 1, 3}))));
    expectEqual({-1, 0, 3, 4, 5}, ListNode::toArray(solution.insertionSortList(ListNode::of({-1, 5, 3, 4, 0}))));
}
