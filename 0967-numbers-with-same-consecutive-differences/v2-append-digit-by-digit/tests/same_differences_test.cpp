#include "../src/same_differences.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static SameDifferences solution;

static std::vector<int> sorted(std::vector<int> a) {
    std::sort(a.begin(), a.end());
    return a;
}

TEST(examples) {
    expectEqual({181, 292, 707, 818, 929}, sorted(solution.numsSameConsecDiff(3, 7)));
    expectEqual({10, 12, 21, 23, 32, 34, 43, 45, 54, 56, 65, 67, 76, 78, 87, 89, 98},
                sorted(solution.numsSameConsecDiff(2, 1)));
    expectEqual({11, 22, 33, 44, 55, 66, 77, 88, 99}, sorted(solution.numsSameConsecDiff(2, 0)));
    expectEqual({90}, sorted(solution.numsSameConsecDiff(2, 9)));
}
