#include "../src/difference_of_two_arrays.hpp"

#include <set>
#include <vector>

#include "check.hpp"

static DifferenceOfTwoArrays solution;

TEST(examples) {
    std::vector<std::vector<int>> r = solution.findDifference({1, 2, 3}, {2, 4, 6});
    expectEqual(std::set<int>{1, 3}, asSet(r[0]));
    expectEqual(std::set<int>{4, 6}, asSet(r[1]));
    std::vector<std::vector<int>> s = solution.findDifference({1, 2, 3, 3}, {1, 1, 2, 2});
    expectEqual({3}, s[0]);
    expectEqual({}, s[1]);
}
