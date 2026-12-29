#include "../src/maximum_candies.hpp"

#include "check.hpp"

static MaximumCandies solution;

TEST(examples) {
    expectEqual(5, solution.maximumCandies({5, 8, 6}, 3));
    expectEqual(0, solution.maximumCandies({2, 5}, 11));
    expectEqual(4, solution.maximumCandies({9, 9}, 4));
    expectEqual(1, solution.maximumCandies({3, 4}, 7));
}
