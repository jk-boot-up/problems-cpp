#include "../src/furthest_houses.hpp"

#include "check.hpp"

static FurthestHouses solution;

TEST(examples) {
    expectEqual(3, solution.maxDistance({1, 1, 1, 6, 1, 1, 1}));
    expectEqual(4, solution.maxDistance({1, 8, 3, 8, 3}));
    expectEqual(1, solution.maxDistance({0, 1}));
    expectEqual(4, solution.maxDistance({2, 3, 2, 2, 5, 2}));
}
