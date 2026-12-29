#include "../src/non_overlapping_intervals.hpp"

#include "check.hpp"

static NonOverlappingIntervals solution;

TEST(examples) {
    expectEqual(1, solution.eraseOverlapIntervals({{1, 2}, {2, 3}, {3, 4}, {1, 3}}));
    expectEqual(2, solution.eraseOverlapIntervals({{1, 2}, {1, 2}, {1, 2}}));
    expectEqual(0, solution.eraseOverlapIntervals({{1, 2}, {2, 3}}));
}
