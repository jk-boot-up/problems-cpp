#include "../src/merge_intervals.hpp"

#include "check.hpp"

static MergeIntervals solution;

TEST(example1) { expectEqual({{1, 6}, {8, 10}, {15, 18}}, solution.merge({{1, 3}, {2, 6}, {8, 10}, {15, 18}})); }

TEST(touching) { expectEqual({{1, 5}}, solution.merge({{1, 4}, {4, 5}})); }

TEST(unsortedAndNested) { expectEqual({{0, 5}}, solution.merge({{2, 3}, {0, 5}, {1, 4}})); }
