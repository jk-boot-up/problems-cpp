#include "../src/sort_array_by_parity.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static SortArrayByParity solution;

static void check(const std::vector<int>& nums) {
    std::vector<int> out = solution.sortArrayByParity(nums);
    bool odd = false;
    for (int x : out) {
        if (x % 2 != 0) odd = true;
        else expectFalse(odd);
    }
    std::vector<int> a = nums;
    std::vector<int> b = out;
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(a, b);
}

TEST(examples) {
    check({3, 1, 2, 4});
    check({0});
    check({1, 3, 5});
    check({2, 7, 0, 9, 9, 4});
}
