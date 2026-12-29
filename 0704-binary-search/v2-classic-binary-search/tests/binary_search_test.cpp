#include "../src/binary_search.hpp"

#include "check.hpp"

static BinarySearch solution;

static void searches(int target, int expected) { expectEqual(expected, solution.search({-1, 0, 3, 5, 9, 12}, target)); }

TEST(searchesTable) {
    searches(9, 4);
    searches(2, -1);
    searches(-1, 0);
    searches(12, 5);
    searches(13, -1);
}
