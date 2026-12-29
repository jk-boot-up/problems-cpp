#include "../src/linked_list_random_node.hpp"

#include <random>
#include <vector>

#include "../src/list_node.hpp"
#include "check.hpp"

TEST(singleNode) { expectEqual(5, LinkedListRandomNode(ListNode::of({5})).getRandom()); }

TEST(roughlyUniform) {
    LinkedListRandomNode solution(ListNode::of({1, 2, 3, 4}), std::mt19937(42));
    std::vector<int> seen(5);
    const int draws = 40'000;
    for (int i = 0; i < draws; ++i) ++seen[solution.getRandom()];
    for (int v = 1; v <= 4; ++v) expectNear(draws / 4.0, seen[v], draws * 0.02);
}
