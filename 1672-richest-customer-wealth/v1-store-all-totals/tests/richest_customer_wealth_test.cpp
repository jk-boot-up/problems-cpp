#include "../src/richest_customer_wealth.hpp"

#include "check.hpp"

static RichestCustomerWealth solution;

TEST(examples) {
    expectEqual(6, solution.maximumWealth({{1, 2, 3}, {3, 2, 1}}));
    expectEqual(10, solution.maximumWealth({{1, 5}, {7, 3}, {3, 5}}));
    expectEqual(17, solution.maximumWealth({{2, 8, 7}, {7, 1, 3}, {1, 9, 5}}));
}
