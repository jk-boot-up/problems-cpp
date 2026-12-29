#include "../src/distanced_sequence.hpp"

#include "check.hpp"

static DistancedSequence solution;

TEST(examples) {
    expectEqual({3, 1, 2, 3, 2}, solution.constructDistancedSequence(3));
    expectEqual({5, 3, 1, 4, 3, 5, 2, 4, 2}, solution.constructDistancedSequence(5));
    expectEqual({1}, solution.constructDistancedSequence(1));
    expectEqual({2, 1, 2}, solution.constructDistancedSequence(2));
}
