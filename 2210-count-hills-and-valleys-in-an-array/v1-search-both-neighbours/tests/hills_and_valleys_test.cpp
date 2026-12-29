#include "../src/hills_and_valleys.hpp"

#include "check.hpp"

static HillsAndValleys solution;

TEST(examples) {
    expectEqual(3, solution.countHillValley({2, 4, 1, 1, 6, 5}));
    expectEqual(0, solution.countHillValley({6, 6, 5, 5, 4, 1}));
    expectEqual(0, solution.countHillValley({1, 1, 1}));
}
