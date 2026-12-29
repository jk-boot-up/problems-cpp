#include "../src/remove_duplicates_ii.hpp"

#include <vector>

#include "check.hpp"

static RemoveDuplicatesII solution;

TEST(example1) {
    std::vector<int> nums = {1, 1, 1, 2, 2, 3};
    int k = solution.removeDuplicates(nums);
    expectEqual({1, 1, 2, 2, 3}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(example2) {
    std::vector<int> nums = {0, 0, 1, 1, 1, 1, 2, 3, 3};
    int k = solution.removeDuplicates(nums);
    expectEqual({0, 0, 1, 1, 2, 3, 3}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(shortArrays) {
    expectEqual(1, solution.removeDuplicates(lvalue(std::vector<int>{1})));
    expectEqual(2, solution.removeDuplicates(lvalue(std::vector<int>{1, 1})));
}
