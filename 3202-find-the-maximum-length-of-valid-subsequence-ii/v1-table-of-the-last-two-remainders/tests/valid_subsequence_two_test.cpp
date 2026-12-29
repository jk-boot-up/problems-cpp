#include "../src/valid_subsequence_two.hpp"

#include "check.hpp"

static ValidSubsequenceTwo solution;

TEST(examples) {
    expectEqual(5, solution.maximumLength({1, 2, 3, 4, 5}, 2));
    expectEqual(4, solution.maximumLength({1, 4, 2, 3, 1, 4}, 3));
    expectEqual(3, solution.maximumLength({7, 9, 2}, 1));
    expectEqual(2, solution.maximumLength({1, 2}, 10));
}
