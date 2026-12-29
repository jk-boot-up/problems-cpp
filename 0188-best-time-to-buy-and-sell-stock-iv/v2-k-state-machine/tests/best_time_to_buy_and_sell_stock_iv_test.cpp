#include "../src/best_time_to_buy_and_sell_stock_iv.hpp"

#include "check.hpp"

static BestTimeToBuyAndSellStockIV solution;

TEST(examples) {
    expectEqual(2, solution.maxProfit(2, {2, 4, 1}));
    expectEqual(7, solution.maxProfit(2, {3, 2, 6, 5, 0, 3}));
}

TEST(limitBinds) {
    expectEqual(6, solution.maxProfit(1, {1, 3, 1, 7}));
    expectEqual(8, solution.maxProfit(2, {1, 3, 1, 7}));
}

TEST(largeK) { expectEqual(8, solution.maxProfit(100, {1, 3, 1, 7})); }
