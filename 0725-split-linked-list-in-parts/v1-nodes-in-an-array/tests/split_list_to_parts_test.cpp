#include "../src/split_list_to_parts.hpp"

#include <iterator>
#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static SplitListToParts solution;

static void check(const std::vector<std::vector<int>>& expected, ListNode* head) {
    std::vector<ListNode*> parts = solution.splitListToParts(head, static_cast<int>(expected.size()));
    expectEqual(static_cast<int>(expected.size()), std::ssize(parts));
    for (int i = 0; i < std::ssize(parts); ++i)
        expectEqual(expected[i], parts[i] == nullptr ? std::vector<int>{} : ListNode::toArray(parts[i]));
}

TEST(examples) {
    check({{1}, {2}, {3}, {}, {}}, ListNode::of({1, 2, 3}));
    check({{1, 2, 3, 4}, {5, 6, 7}, {8, 9, 10}}, ListNode::of({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
    check({{}, {}}, nullptr);
}
