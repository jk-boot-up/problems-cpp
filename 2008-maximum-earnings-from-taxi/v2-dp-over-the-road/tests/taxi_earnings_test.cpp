#include "../src/taxi_earnings.hpp"

#include "check.hpp"

static TaxiEarnings solution;

TEST(examples) {
    expectEqual(7LL, solution.maxTaxiEarnings(5, {{2, 5, 4}, {1, 5, 1}}));
    expectEqual(20LL, solution.maxTaxiEarnings(
                          20, {{1, 6, 1}, {3, 10, 2}, {10, 12, 3}, {11, 12, 2}, {12, 15, 2}, {13, 18, 1}}));
    expectEqual(6LL, solution.maxTaxiEarnings(4, {{1, 2, 1}, {2, 4, 2}, {1, 4, 1}}));
}
