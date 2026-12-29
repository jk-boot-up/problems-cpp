#include "../src/shuffle_array.hpp"

#include <algorithm>
#include <iterator>
#include <map>
#include <random>
#include <vector>

#include "check.hpp"

TEST(resetAndPermutation) {
    ShuffleArray solution({1, 2, 3, 4, 5});
    std::vector<int> sorted = solution.shuffle();
    std::sort(sorted.begin(), sorted.end());
    expectEqual({1, 2, 3, 4, 5}, sorted);
    expectEqual({1, 2, 3, 4, 5}, solution.reset());
}

TEST(allPermutationsEquallyLikely) {
    ShuffleArray solution({1, 2, 3}, std::mt19937(1));
    std::map<std::vector<int>, int> seen;
    const int draws = 60'000;
    for (int i = 0; i < draws; ++i) ++seen[solution.shuffle()];
    expectEqual(6, std::ssize(seen));
    for (const auto& [permutation, count] : seen) expectNear(draws / 6.0, count, draws * 0.01);
}
