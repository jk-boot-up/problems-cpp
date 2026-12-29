#include "../src/final_prices.hpp"

#include "check.hpp"

static FinalPrices solution;

TEST(examples) {
    expectEqual({4, 2, 4, 2, 3}, solution.finalPrices({8, 4, 6, 2, 3}));
    expectEqual({1, 2, 3, 4, 5}, solution.finalPrices({1, 2, 3, 4, 5}));
    expectEqual({9, 0, 1, 6}, solution.finalPrices({10, 1, 1, 6}));
}
