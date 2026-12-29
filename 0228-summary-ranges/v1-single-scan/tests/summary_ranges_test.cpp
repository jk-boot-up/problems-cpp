#include "../src/summary_ranges.hpp"

#include "check.hpp"

static SummaryRanges solution;

TEST(example1) { expectEqual({"0->2", "4->5", "7"}, solution.summaryRanges({0, 1, 2, 4, 5, 7})); }

TEST(example2) { expectEqual({"0", "2->4", "6", "8->9"}, solution.summaryRanges({0, 2, 3, 4, 6, 8, 9})); }

TEST(empty) { expectEqual({}, solution.summaryRanges({})); }
