#include "../src/coin_change_ii.hpp"

#include "check.hpp"

static CoinChangeII solution;

TEST(examples) {
    expectEqual(4, solution.change(5, {1, 2, 5}));
    expectEqual(0, solution.change(3, {2}));
    expectEqual(1, solution.change(10, {10}));
    expectEqual(1, solution.change(0, {7}));
}
