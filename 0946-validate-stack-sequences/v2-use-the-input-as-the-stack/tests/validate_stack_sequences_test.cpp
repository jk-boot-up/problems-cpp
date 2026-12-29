#include "../src/validate_stack_sequences.hpp"

#include "check.hpp"

static ValidateStackSequences solution;

TEST(examples) {
    expectTrue(solution.validateStackSequences({1, 2, 3, 4, 5}, {4, 5, 3, 2, 1}));
    expectFalse(solution.validateStackSequences({1, 2, 3, 4, 5}, {4, 3, 5, 1, 2}));
    expectTrue(solution.validateStackSequences({1}, {1}));
    expectTrue(solution.validateStackSequences({2, 1, 0}, {1, 2, 0}));
}
