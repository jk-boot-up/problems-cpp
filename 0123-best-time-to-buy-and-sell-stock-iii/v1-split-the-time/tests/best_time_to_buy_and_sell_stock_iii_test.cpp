#include "../src/best_time_to_buy_and_sell_stock_iii.hpp"

#include "check.hpp"

static BestTimeToBuyAndSellStockIII solution;

TEST(twoTrades) { expectEqual(6, solution.maxProfit({3, 3, 5, 0, 0, 3, 1, 4})); }

TEST(oneTradeEnough) { expectEqual(4, solution.maxProfit({1, 2, 3, 4, 5})); }

TEST(none) {
    expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1}));
    expectEqual(0, solution.maxProfit({1}));
}
