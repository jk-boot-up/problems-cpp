#include "../src/fruits_into_baskets.hpp"

#include "check.hpp"

static FruitsIntoBaskets solution;

TEST(examples) {
    expectEqual(1, solution.numOfUnplacedFruits({4, 2, 5}, {3, 5, 4}));
    expectEqual(0, solution.numOfUnplacedFruits({3, 6, 1}, {6, 4, 7}));
    expectEqual(1, solution.numOfUnplacedFruits({9}, {8}));
}
