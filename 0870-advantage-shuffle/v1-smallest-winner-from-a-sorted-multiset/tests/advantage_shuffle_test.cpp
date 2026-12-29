#include "../src/advantage_shuffle.hpp"

#include <algorithm>
#include <iterator>
#include <vector>

#include "check.hpp"

static AdvantageShuffle solution;

static void check(int wins, const std::vector<int>& a, const std::vector<int>& b) {
    std::vector<int> r = solution.advantageCount(a, b);
    int count = 0;
    for (int i = 0; i < std::ssize(b); ++i)
        if (r[i] > b[i]) ++count;
    expectEqual(wins, count);
    std::vector<int> x = a;
    std::vector<int> y = r;
    std::sort(x.begin(), x.end());
    std::sort(y.begin(), y.end());
    expectEqual(x, y);
}

TEST(examples) {
    check(4, {2, 7, 11, 15}, {1, 10, 4, 11});
    check(3, {12, 24, 8, 32}, {13, 25, 32, 11});
    check(0, {1, 1}, {1, 1});
    check(2, {2, 0, 4, 1, 2}, {9, 3, 0, 9, 9});
}
