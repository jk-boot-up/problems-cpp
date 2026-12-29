#include "../src/kth_largest.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static KthLargest solution;

TEST(examples) {
    expectEqual(5, solution.findKthLargest(lvalue(std::vector<int>{3, 2, 1, 5, 6, 4}), 2));
    expectEqual(4, solution.findKthLargest(lvalue(std::vector<int>{3, 2, 3, 1, 2, 4, 5, 5, 6}), 4));
}

TEST(duplicates) { expectEqual(1, solution.findKthLargest(lvalue(std::vector<int>{1, 1, 1, 1}), 3)); }

TEST(randomAgainstSort) {
    Random rnd(3);
    std::vector<int> a(2000);
    for (int& v : a) v = rnd.nextInt(-100, 100);
    std::vector<int> sorted = a;
    std::sort(sorted.begin(), sorted.end());
    for (int k : {1, 7, 1000, 2000}) expectEqual(sorted[sorted.size() - k], solution.findKthLargest(a, k));
}
