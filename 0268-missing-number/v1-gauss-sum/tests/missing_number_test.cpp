#include "../src/missing_number.hpp"

#include "check.hpp"

static MissingNumber solution;

TEST(examples) {
    expectEqual(2, solution.missingNumber({3, 0, 1}));
    expectEqual(2, solution.missingNumber({0, 1}));
    expectEqual(8, solution.missingNumber({9, 6, 4, 2, 3, 5, 7, 0, 1}));
}

TEST(zeroMissing) { expectEqual(0, solution.missingNumber({1})); }
