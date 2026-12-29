#include "../src/unique_frequencies.hpp"

#include "check.hpp"

static UniqueFrequencies solution;

TEST(examples) {
    expectEqual(0, solution.minDeletions("aab"));
    expectEqual(2, solution.minDeletions("aaabbbcc"));
    expectEqual(2, solution.minDeletions("ceabaacb"));
    expectEqual(3, solution.minDeletions("abcd"));
}
