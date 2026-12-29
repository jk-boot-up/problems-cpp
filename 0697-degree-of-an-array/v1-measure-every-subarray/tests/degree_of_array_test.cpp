#include "../src/degree_of_array.hpp"

#include "check.hpp"

static DegreeOfArray solution;

TEST(examples) {
    expectEqual(2, solution.findShortestSubArray({1, 2, 2, 3, 1}));
    expectEqual(6, solution.findShortestSubArray({1, 2, 2, 3, 1, 4, 2}));
    expectEqual(1, solution.findShortestSubArray({7}));
    expectEqual(1, solution.findShortestSubArray({1, 2, 3}));
}
