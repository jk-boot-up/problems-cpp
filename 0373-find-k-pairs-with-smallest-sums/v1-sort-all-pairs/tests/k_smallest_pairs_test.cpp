#include "../src/k_smallest_pairs.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static KSmallestPairs solution;

TEST(example1) { expectEqual({{1, 2}, {1, 4}, {1, 6}}, solution.kSmallestPairs({1, 7, 11}, {2, 4, 6}, 3)); }

TEST(sumsOnly) {
    std::vector<int> sums;
    for (const std::vector<int>& pair : solution.kSmallestPairs({1, 1, 2}, {1, 2, 3}, 2))
        sums.push_back(pair[0] + pair[1]);
    expectEqual({2, 2}, sums);
}

TEST(allPairs) { expectEqual(4, std::ssize(solution.kSmallestPairs({1, 2}, {3, 4}, 4))); }
