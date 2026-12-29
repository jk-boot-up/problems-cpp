#include "../src/coin_change.hpp"

#include "check.hpp"

static CoinChange solution;

TEST(examples) {
    expectEqual(3, solution.coinChange({1, 2, 5}, 11));
    expectEqual(-1, solution.coinChange({2}, 3));
    expectEqual(0, solution.coinChange({1}, 0));
}

TEST(greedyFails) { expectEqual(2, solution.coinChange({1, 3, 4}, 6)); }

TEST(hugeCoin) { expectEqual(1, solution.coinChange({2147483647, 1}, 1)); }
