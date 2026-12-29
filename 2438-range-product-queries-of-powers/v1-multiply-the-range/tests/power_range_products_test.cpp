#include "../src/power_range_products.hpp"

#include "check.hpp"

static PowerRangeProducts solution;

TEST(examples) {
    expectEqual({2, 4, 64}, solution.productQueries(15, {{0, 1}, {2, 2}, {0, 3}}));
    expectEqual({2}, solution.productQueries(2, {{0, 0}}));
    expectEqual({8}, solution.productQueries(9, {{0, 1}}));
    expectEqual({162830473}, solution.productQueries(508562502, {{0, 10}}));
}
