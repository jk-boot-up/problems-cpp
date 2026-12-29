#include "../src/largest_divisible_subset.hpp"

#include <algorithm>
#include <iterator>
#include <vector>

#include "check.hpp"

static LargestDivisibleSubset solution;

static void check(int size, const std::vector<int>& nums) {
    std::vector<int> out = solution.largestDivisibleSubset(nums);
    expectEqual(size, std::ssize(out));
    std::sort(out.begin(), out.end());
    for (int i = 0; i < size; ++i) {
        expectTrue(std::find(nums.begin(), nums.end(), out[i]) != nums.end());
        for (int j = 0; j < i; ++j) expectEqual(0, out[i] % out[j]);
    }
}

TEST(examples) {
    check(2, {1, 2, 3});
    check(4, {1, 2, 4, 8});
    check(1, {7});
    check(4, {3, 4, 16, 8, 2});
    check(6, {9, 18, 54, 90, 108, 180, 360, 540, 720});
}
