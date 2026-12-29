#include "../src/stock_with_cooldown.hpp"

#include "check.hpp"

static StockWithCooldown solution;

TEST(examples) {
    expectEqual(3, solution.maxProfit({1, 2, 3, 0, 2}));
    expectEqual(0, solution.maxProfit({1}));
    expectEqual(3, solution.maxProfit({2, 1, 4}));
}
