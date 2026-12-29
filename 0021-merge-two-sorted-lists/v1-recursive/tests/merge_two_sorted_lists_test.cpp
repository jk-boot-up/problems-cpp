#include "../src/merge_two_sorted_lists.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static MergeTwoSortedLists solution;

TEST(interleaved) {
    expectEqual({1, 1, 2, 3, 4, 4},
                ListNode::toArray(solution.mergeTwoLists(ListNode::of({1, 2, 4}), ListNode::of({1, 3, 4}))));
}

TEST(bothEmpty) { expectTrue(solution.mergeTwoLists(nullptr, nullptr) == nullptr); }

TEST(oneEmpty) { expectEqual({0}, ListNode::toArray(solution.mergeTwoLists(nullptr, ListNode::of({0})))); }
