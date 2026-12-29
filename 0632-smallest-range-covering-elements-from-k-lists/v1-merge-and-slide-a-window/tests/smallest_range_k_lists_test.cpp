#include "../src/smallest_range_k_lists.hpp"

#include "check.hpp"

static SmallestRangeKLists solution;

TEST(examples) {
    expectEqual({20, 24}, solution.smallestRange({{4, 10, 15, 24, 26}, {0, 9, 12, 20}, {5, 18, 22, 30}}));
    expectEqual({1, 1}, solution.smallestRange({{1, 2, 3}, {1, 2, 3}, {1, 2, 3}}));
    expectEqual({7, 7}, solution.smallestRange({{7}}));
    expectEqual({3, 10}, solution.smallestRange({{1, 3}, {10, 20}}));
}
