#include "../src/good_triplets.hpp"

#include "check.hpp"

static GoodTriplets solution;

TEST(examples) {
    expectEqual(4, solution.countGoodTriplets({3, 0, 1, 1, 9, 7}, 7, 2, 3));
    expectEqual(0, solution.countGoodTriplets({1, 1, 2, 2, 3}, 0, 0, 1));
    expectEqual(4, solution.countGoodTriplets({5, 5, 5, 5}, 0, 0, 0));
}
