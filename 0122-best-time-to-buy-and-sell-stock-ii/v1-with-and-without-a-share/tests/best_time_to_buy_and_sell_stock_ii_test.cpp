#include "../src/best_time_to_buy_and_sell_stock_ii.hpp"

#include "check.hpp"

static BestTimeToBuyAndSellStockII solution;

TEST(example1) { expectEqual(7, solution.maxProfit({7, 1, 5, 3, 6, 4})); }

TEST(increasing) { expectEqual(4, solution.maxProfit({1, 2, 3, 4, 5})); }

TEST(decreasing) { expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1})); }
