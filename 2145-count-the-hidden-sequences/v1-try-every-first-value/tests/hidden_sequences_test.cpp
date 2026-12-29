#include "../src/hidden_sequences.hpp"

#include "check.hpp"

static HiddenSequences solution;

TEST(examples) {
    expectEqual(2, solution.numberOfArrays({1, -3, 4}, 1, 6));
    expectEqual(4, solution.numberOfArrays({3, -4, 5, 1, -2}, -4, 5));
    expectEqual(0, solution.numberOfArrays({4, -7, 2}, 3, 6));
}
