#include "../src/stock_with_fee.hpp"

#include "check.hpp"

static StockWithFee solution;

TEST(examples) {
    expectEqual(8, solution.maxProfit({1, 3, 2, 8, 4, 9}, 2));
    expectEqual(6, solution.maxProfit({1, 3, 7, 5, 10, 3}, 3));
}
