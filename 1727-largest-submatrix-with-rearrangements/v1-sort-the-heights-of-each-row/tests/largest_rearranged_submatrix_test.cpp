#include "../src/largest_rearranged_submatrix.hpp"

#include "check.hpp"

static LargestRearrangedSubmatrix solution;

TEST(examples) {
    expectEqual(4, solution.largestSubmatrix({{0, 0, 1}, {1, 1, 1}, {1, 0, 1}}));
    expectEqual(3, solution.largestSubmatrix({{1, 0, 1, 0, 1}}));
    expectEqual(2, solution.largestSubmatrix({{1, 1, 0}, {1, 0, 1}}));
    expectEqual(0, solution.largestSubmatrix({{0}}));
}
