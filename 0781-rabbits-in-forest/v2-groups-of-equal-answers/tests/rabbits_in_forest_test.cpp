#include "../src/rabbits_in_forest.hpp"

#include "check.hpp"

static RabbitsInForest solution;

TEST(examples) {
    expectEqual(5, solution.numRabbits({1, 1, 2}));
    expectEqual(11, solution.numRabbits({10, 10, 10}));
    expectEqual(5, solution.numRabbits({1, 0, 1, 0, 0}));
    expectEqual(11, solution.numRabbits({2, 2, 2, 2, 2, 2, 2, 1, 1}));
}
