#include "../src/find_peak_element.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static FindPeakElement solution;

static bool isPeak(const std::vector<int>& a, int i) {
    return (i == 0 || a[i] > a[i - 1]) && (i == std::ssize(a) - 1 || a[i] > a[i + 1]);
}

TEST(examples) {
    std::vector<int> a = {1, 2, 3, 1};
    expectEqual(2, solution.findPeakElement(a));
    std::vector<int> b = {1, 2, 1, 3, 5, 6, 4};
    expectTrue(isPeak(b, solution.findPeakElement(b)));
}

TEST(edges) {
    expectEqual(0, solution.findPeakElement({1}));
    expectEqual(0, solution.findPeakElement({3, 2, 1}));
    expectEqual(2, solution.findPeakElement({1, 2, 3}));
}
