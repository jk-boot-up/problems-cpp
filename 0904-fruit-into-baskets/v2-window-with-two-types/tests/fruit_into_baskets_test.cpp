#include "../src/fruit_into_baskets.hpp"

#include "check.hpp"

static FruitIntoBaskets solution;

TEST(examples) {
    expectEqual(3, solution.totalFruit({1, 2, 1}));
    expectEqual(3, solution.totalFruit({0, 1, 2, 2}));
    expectEqual(4, solution.totalFruit({1, 2, 3, 2, 2}));
    expectEqual(5, solution.totalFruit({3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4}));
}
