#include "../src/search_rotated_array.hpp"

#include "check.hpp"

static SearchRotatedArray solution;

static void searches(int target, int expected) {
    expectEqual(expected, solution.search({4, 5, 6, 7, 0, 1, 2}, target));
}

TEST(searchesTable) {
    searches(0, 4);
    searches(3, -1);
    searches(4, 0);
    searches(2, 6);
    searches(7, 3);
}

TEST(single) {
    expectEqual(-1, solution.search({1}, 0));
    expectEqual(0, solution.search({1}, 1));
}
