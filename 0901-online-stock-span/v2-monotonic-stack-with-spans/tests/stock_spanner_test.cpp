#include "../src/stock_spanner.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

TEST(example) {
    StockSpanner s;
    std::vector<int> prices = {100, 80, 60, 70, 60, 75, 85};
    std::vector<int> spans = {1, 1, 1, 2, 1, 4, 6};
    for (int i = 0; i < std::ssize(prices); ++i) expectEqual(spans[i], s.next(prices[i]));
}
