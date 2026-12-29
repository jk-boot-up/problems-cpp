#include "../src/rotate_array.hpp"

#include <vector>

#include "check.hpp"

static RotateArray solution;

TEST(example1) {
    std::vector<int> nums = {1, 2, 3, 4, 5, 6, 7};
    solution.rotate(nums, 3);
    expectEqual({5, 6, 7, 1, 2, 3, 4}, nums);
}

TEST(example2) {
    std::vector<int> nums = {-1, -100, 3, 99};
    solution.rotate(nums, 2);
    expectEqual({3, 99, -1, -100}, nums);
}

TEST(kLargerThanLength) {
    std::vector<int> nums = {1, 2};
    solution.rotate(nums, 3);
    expectEqual({2, 1}, nums);
}

TEST(kZero) {
    std::vector<int> nums = {1, 2, 3};
    solution.rotate(nums, 0);
    expectEqual({1, 2, 3}, nums);
}
