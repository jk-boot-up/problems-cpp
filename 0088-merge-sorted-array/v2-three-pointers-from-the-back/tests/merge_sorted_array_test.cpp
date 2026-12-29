#include "../src/merge_sorted_array.hpp"

#include <vector>

#include "check.hpp"

static MergeSortedArray solution;

TEST(mergesInterleavedValues) {
    std::vector<int> nums1 = {1, 2, 3, 0, 0, 0};
    solution.merge(nums1, 3, {2, 5, 6}, 3);
    expectEqual({1, 2, 2, 3, 5, 6}, nums1);
}

TEST(emptySecondArray) {
    std::vector<int> nums1 = {1};
    solution.merge(nums1, 1, {}, 0);
    expectEqual({1}, nums1);
}

TEST(emptyFirstArray) {
    std::vector<int> nums1 = {0};
    solution.merge(nums1, 0, {1}, 1);
    expectEqual({1}, nums1);
}

TEST(allOfSecondAreSmaller) {
    std::vector<int> nums1 = {4, 5, 6, 0, 0, 0};
    solution.merge(nums1, 3, {1, 2, 3}, 3);
    expectEqual({1, 2, 3, 4, 5, 6}, nums1);
}
