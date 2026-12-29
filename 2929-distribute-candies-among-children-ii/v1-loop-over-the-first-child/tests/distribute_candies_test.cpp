#include "../src/distribute_candies.hpp"

#include "check.hpp"

static DistributeCandies solution;

TEST(examples) {
    expectEqual(3LL, solution.distributeCandies(5, 2));
    expectEqual(10LL, solution.distributeCandies(3, 3));
    expectEqual(0LL, solution.distributeCandies(7, 2));
    expectEqual(500001500001LL, solution.distributeCandies(1000000, 1000000));
}
