#include "../src/largest_sum_subsequence.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static LargestSumSubsequence solution;

static void check(int sum, const std::vector<int>& nums, int k) {
    std::vector<int> out = solution.maxSubsequence(nums, k);
    expectEqual(k, std::ssize(out));
    int at = 0, total = 0;
    for (int x : nums)
        if (at < k && out[at] == x) total += out[at++];
    expectEqual(k, at);
    expectEqual(sum, total);
}

TEST(examples) {
    check(6, {2, 1, 3, 3}, 2);
    check(6, {-1, -2, 3, 4}, 3);
    check(7, {3, 4, 3, 3}, 2);
    check(-1, {-1}, 1);
}
