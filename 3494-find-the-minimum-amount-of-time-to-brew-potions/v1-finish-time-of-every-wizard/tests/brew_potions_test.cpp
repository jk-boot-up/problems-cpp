#include "../src/brew_potions.hpp"

#include "check.hpp"

static BrewPotions solution;

TEST(examples) {
    expectEqual(110LL, solution.minTime({1, 5, 2, 4}, {5, 1, 4, 2}));
    expectEqual(5LL, solution.minTime({1, 1, 1}, {1, 1, 1}));
    expectEqual(21LL, solution.minTime({1, 2, 3, 4}, {1, 2}));
    expectEqual(25000000LL, solution.minTime({5000}, {5000}));
}
