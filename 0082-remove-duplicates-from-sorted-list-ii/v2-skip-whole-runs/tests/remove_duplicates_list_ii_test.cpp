#include "../src/remove_duplicates_list_ii.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static RemoveDuplicatesListII solution;

TEST(middleRuns) {
    expectEqual({1, 2, 5}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 2, 3, 3, 4, 4, 5}))));
}

TEST(runAtHead) { expectEqual({2, 3}, ListNode::toArray(solution.deleteDuplicates(ListNode::of({1, 1, 1, 2, 3})))); }

TEST(allDuplicates) { expectTrue(solution.deleteDuplicates(ListNode::of({1, 1})) == nullptr); }
