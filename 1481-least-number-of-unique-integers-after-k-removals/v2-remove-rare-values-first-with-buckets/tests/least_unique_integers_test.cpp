#include "../src/least_unique_integers.hpp"

#include "check.hpp"

static LeastUniqueIntegers solution;

TEST(examples) {
    expectEqual(1, solution.findLeastNumOfUniqueInts({5, 5, 4}, 1));
    expectEqual(2, solution.findLeastNumOfUniqueInts({4, 3, 1, 1, 3, 3, 2}, 3));
    expectEqual(0, solution.findLeastNumOfUniqueInts({1, 1}, 2));
    expectEqual(3, solution.findLeastNumOfUniqueInts({1, 2, 3}, 0));
}
