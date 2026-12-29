#include "../src/most_frequent_after_increments.hpp"

#include "check.hpp"

static MostFrequentAfterIncrements solution;

TEST(examples) {
    expectEqual(3, solution.maxFrequency({1, 2, 4}, 5));
    expectEqual(2, solution.maxFrequency({1, 4, 8, 13}, 5));
    expectEqual(1, solution.maxFrequency({3, 9, 6}, 2));
    expectEqual(4, solution.maxFrequency({7, 7, 7, 7}, 1));
}
