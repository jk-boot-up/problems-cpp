#include "../src/infection_sequences.hpp"

#include "check.hpp"

static InfectionSequences solution;

TEST(examples) {
    expectEqual(4, solution.numberOfSequence(5, {0, 4}));
    expectEqual(3, solution.numberOfSequence(4, {1}));
    expectEqual(1, solution.numberOfSequence(3, {0}));
    expectEqual(60, solution.numberOfSequence(7, {1, 4}));
}
