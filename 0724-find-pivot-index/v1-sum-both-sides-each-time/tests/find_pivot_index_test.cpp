#include "../src/find_pivot_index.hpp"

#include "check.hpp"

static FindPivotIndex solution;

TEST(examples) {
    expectEqual(3, solution.pivotIndex({1, 7, 3, 6, 5, 6}));
    expectEqual(-1, solution.pivotIndex({1, 2, 3}));
    expectEqual(0, solution.pivotIndex({2, 1, -1}));
}
