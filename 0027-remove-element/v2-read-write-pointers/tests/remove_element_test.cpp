#include "../src/remove_element.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static RemoveElement solution;

static void assertPrefix(const std::vector<int>& expected, const std::vector<int>& nums, int k) {
    expectEqual(static_cast<int>(expected.size()), k);
    std::vector<int> head = std::vector<int>(nums.begin(), nums.begin() + k);
    std::sort(head.begin(), head.end());
    std::vector<int> exp = expected;
    std::sort(exp.begin(), exp.end());
    expectEqual(exp, head);
}

TEST(example1) {
    std::vector<int> nums = {3, 2, 2, 3};
    assertPrefix({2, 2}, nums, solution.removeElement(nums, 3));
}

TEST(example2) {
    std::vector<int> nums = {0, 1, 2, 2, 3, 0, 4, 2};
    assertPrefix({0, 1, 3, 0, 4}, nums, solution.removeElement(nums, 2));
}

TEST(emptyArray) { expectEqual(0, solution.removeElement(lvalue(std::vector<int>{}), 1)); }

TEST(allRemoved) {
    std::vector<int> nums = {7, 7, 7};
    expectEqual(0, solution.removeElement(nums, 7));
}
