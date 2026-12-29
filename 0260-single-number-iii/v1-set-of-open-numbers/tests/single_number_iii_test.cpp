#include "../src/single_number_iii.hpp"

#include <algorithm>
#include <climits>
#include <vector>

#include "check.hpp"

static SingleNumberIII solution;

static std::vector<int> sorted(std::vector<int> a) {
    std::sort(a.begin(), a.end());
    return a;
}

TEST(examples) {
    expectEqual({3, 5}, sorted(solution.singleNumber({1, 2, 1, 3, 2, 5})));
    expectEqual({-1, 0}, sorted(solution.singleNumber({-1, 0})));
    expectEqual({0, 1}, sorted(solution.singleNumber({0, 1})));
    expectEqual({INT_MIN, 7}, sorted(solution.singleNumber({7, 4, INT_MIN, 4})));
}
