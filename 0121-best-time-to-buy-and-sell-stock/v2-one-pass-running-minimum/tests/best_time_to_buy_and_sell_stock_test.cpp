#include "../src/best_time_to_buy_and_sell_stock.hpp"

#include "check.hpp"

static BestTimeToBuyAndSellStock solution;

TEST(example1) { expectEqual(5, solution.maxProfit({7, 1, 5, 3, 6, 4})); }

TEST(decreasingPrices) { expectEqual(0, solution.maxProfit({7, 6, 4, 3, 1})); }

TEST(singleDay) { expectEqual(0, solution.maxProfit({3})); }
