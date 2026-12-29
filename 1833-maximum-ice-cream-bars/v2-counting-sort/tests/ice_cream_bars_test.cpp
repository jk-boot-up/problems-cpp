#include "../src/ice_cream_bars.hpp"

#include "check.hpp"

static IceCreamBars solution;

TEST(examples) {
    expectEqual(4, solution.maxIceCream({1, 3, 2, 4, 1}, 7));
    expectEqual(0, solution.maxIceCream({10, 6, 8, 7, 7, 8}, 5));
    expectEqual(6, solution.maxIceCream({1, 6, 3, 1, 2, 5}, 20));
}
