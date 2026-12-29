#include "../src/merge_k_sorted_lists.hpp"

#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static MergeKSortedLists solution;

TEST(three) {
    std::vector<ListNode*> lists = {ListNode::of({1, 4, 5}), ListNode::of({1, 3, 4}), ListNode::of({2, 6})};
    expectEqual({1, 1, 2, 3, 4, 4, 5, 6}, ListNode::toArray(solution.mergeKLists(lists)));
}

TEST(empty) {
    expectTrue(solution.mergeKLists({}) == nullptr);
    expectTrue(solution.mergeKLists({nullptr}) == nullptr);
}

TEST(many) {
    std::vector<ListNode*> lists(7);
    for (int i = 0; i < 7; ++i) lists[i] = ListNode::of({i, i + 7, i + 14});
    std::vector<int> expected(21);
    for (int i = 0; i < 21; ++i) expected[i] = i;
    expectEqual(expected, ListNode::toArray(solution.mergeKLists(lists)));
}
