#include "../src/successful_pairs.hpp"

#include "check.hpp"

static SuccessfulPairs solution;

TEST(examples) {
    expectEqual({4, 0, 3}, solution.successfulPairs({5, 1, 3}, {1, 2, 3, 4, 5}, 7));
    expectEqual({2, 0, 2}, solution.successfulPairs({3, 1, 2}, {8, 5, 8}, 16));
}
