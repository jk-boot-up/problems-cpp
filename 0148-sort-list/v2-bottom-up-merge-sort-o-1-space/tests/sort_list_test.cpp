#include "../src/sort_list.hpp"

#include <algorithm>
#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

static SortList solution;

TEST(four) { expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.sortList(ListNode::of({4, 2, 1, 3})))); }

TEST(withNegatives) {
    expectEqual({-1, 0, 3, 4, 5}, ListNode::toArray(solution.sortList(ListNode::of({-1, 5, 3, 4, 0}))));
}

TEST(empty) { expectTrue(solution.sortList(nullptr) == nullptr); }

TEST(random) {
    Random rnd(7);
    std::vector<int> values(1000);
    for (int& v : values) v = rnd.nextInt(-100, 100);
    std::vector<int> expected = values;
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, ListNode::toArray(solution.sortList(ListNode::of(values))));
}
