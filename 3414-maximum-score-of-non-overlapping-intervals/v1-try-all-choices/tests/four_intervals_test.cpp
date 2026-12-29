#include "../src/four_intervals.hpp"

#include <vector>

#include "check.hpp"

static FourIntervals solution;

static std::vector<int> choose(const std::vector<std::vector<int>>& intervals) {
    std::vector<std::vector<int>> in;
    for (const std::vector<int>& x : intervals) in.push_back({x[0], x[1], x[2]});
    return solution.maximumWeight(in);
}

TEST(examples) {
    expectEqual({2, 3}, choose({{1, 3, 2}, {4, 5, 2}, {1, 5, 5}, {6, 9, 3}, {6, 7, 1}, {8, 9, 1}}));
    expectEqual({1, 3, 5, 6}, choose({{5, 8, 1}, {6, 7, 7}, {4, 7, 3}, {9, 10, 6}, {7, 8, 2}, {11, 14, 3}, {3, 5, 5}}));
    expectEqual({0}, choose({{1, 5, 4}, {5, 9, 4}}));
}
