#include "../src/peak_index_in_mountain.hpp"

#include "check.hpp"

static PeakIndexInMountain solution;

TEST(examples) {
    expectEqual(1, solution.peakIndexInMountainArray({0, 1, 0}));
    expectEqual(1, solution.peakIndexInMountainArray({0, 2, 1, 0}));
    expectEqual(4, solution.peakIndexInMountainArray({1, 3, 5, 7, 9, 4, 2}));
}
