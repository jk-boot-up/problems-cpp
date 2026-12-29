#include "../src/longest_consecutive_sequence.hpp"

#include "check.hpp"

static LongestConsecutiveSequence solution;

TEST(example1) { expectEqual(4, solution.longestConsecutive({100, 4, 200, 1, 3, 2})); }

TEST(withDuplicates) { expectEqual(9, solution.longestConsecutive({0, 3, 7, 2, 5, 8, 4, 6, 0, 1})); }

TEST(empty) { expectEqual(0, solution.longestConsecutive({})); }
