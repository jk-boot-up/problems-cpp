#include "../src/first_missing_positive.hpp"

#include "check.hpp"

static FirstMissingPositive solution;

TEST(examples) {
    expectEqual(3, solution.firstMissingPositive({1, 2, 0}));
    expectEqual(2, solution.firstMissingPositive({3, 4, -1, 1}));
    expectEqual(1, solution.firstMissingPositive({7, 8, 9, 11, 12}));
}

TEST(duplicatesAndFull) {
    expectEqual(2, solution.firstMissingPositive({1, 1}));
    expectEqual(4, solution.firstMissingPositive({3, 1, 2}));
}
