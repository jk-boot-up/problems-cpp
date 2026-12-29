#include "../src/restore_array_from_pairs.hpp"

#include <algorithm>
#include <iterator>
#include <random>
#include <vector>

#include "check.hpp"

static RestoreArrayFromPairs solution;

static void check(const std::vector<int>& expected) {
    std::vector<std::vector<int>> pairs;
    for (int i = 1; i < std::ssize(expected); ++i) {
        if (i % 2 == 0) pairs.push_back({expected[i], expected[i - 1]});
        else pairs.push_back({expected[i - 1], expected[i]});
    }
    std::shuffle(pairs.begin(), pairs.end(), std::mt19937(7));
    std::vector<int> got = solution.restoreArray(pairs);
    if (got[0] != expected[0]) std::reverse(got.begin(), got.end());  // both directions are correct
    expectEqual(expected, got);
}

TEST(examples) {
    check({1, 2, 3, 4});
    check({-2, 4, 1, -3});
    check({100000, -100000});
    check({5, 9, -1, 0, 7, 3, 12});
}
