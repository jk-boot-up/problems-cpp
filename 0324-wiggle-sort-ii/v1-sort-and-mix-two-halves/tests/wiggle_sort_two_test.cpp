#include "../src/wiggle_sort_two.hpp"

#include <algorithm>
#include <iterator>
#include <vector>

#include "check.hpp"

static WiggleSortTwo solution;

static void check(const std::vector<int>& nums) {
    std::vector<int> a = nums;
    std::vector<int> b = nums;
    solution.wiggleSort(a);
    for (int i = 1; i < std::ssize(a); ++i) expectTrue(i % 2 == 1 ? a[i - 1] < a[i] : a[i - 1] > a[i]);
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(b, a);
}

TEST(examples) {
    check({1, 5, 1, 1, 6, 4});
    check({1, 3, 2, 2, 3, 1});
    check({4, 5, 5, 6});
    check({1});
    check({1, 1, 2, 1, 2, 2, 1});
}
