#include "../src/remove_duplicates.hpp"

#include <vector>

#include "check.hpp"

static RemoveDuplicates solution;

TEST(example1) {
    std::vector<int> nums = {1, 1, 2};
    int k = solution.removeDuplicates(nums);
    expectEqual({1, 2}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(example2) {
    std::vector<int> nums = {0, 0, 1, 1, 1, 2, 2, 3, 3, 4};
    int k = solution.removeDuplicates(nums);
    expectEqual({0, 1, 2, 3, 4}, std::vector<int>(nums.begin(), nums.begin() + k));
}

TEST(singleElement) { expectEqual(1, solution.removeDuplicates(lvalue(std::vector<int>{5}))); }

TEST(allSame) {
    std::vector<int> nums = {2, 2, 2, 2};
    expectEqual(1, solution.removeDuplicates(nums));
}
