#include "../src/smaller_than_current.hpp"

#include "check.hpp"

static SmallerThanCurrent solution;

TEST(examples) {
    expectEqual({4, 0, 1, 1, 3}, solution.smallerNumbersThanCurrent({8, 1, 2, 2, 3}));
    expectEqual({2, 1, 0, 3}, solution.smallerNumbersThanCurrent({6, 5, 4, 8}));
    expectEqual({0, 0, 0, 0}, solution.smallerNumbersThanCurrent({7, 7, 7, 7}));
}
