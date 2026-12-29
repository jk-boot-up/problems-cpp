#include "../src/deduplicate_sorted_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static DeduplicateSortedList solution;

TEST(examples) {
    expectEqual({1, 2}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 2}))));
    expectEqual({1, 2, 3}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 2, 3, 3}))));
    expectEqual({4}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({4, 4, 4}))));
    expectTrue(solution.deleteDuplicates(nullptr) == nullptr);
}
