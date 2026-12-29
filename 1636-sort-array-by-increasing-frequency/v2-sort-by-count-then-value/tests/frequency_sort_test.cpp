#include "../src/frequency_sort.hpp"

#include "check.hpp"

static FrequencySort solution;

TEST(examples) {
    expectEqual({3, 1, 1, 2, 2, 2}, solution.frequencySort({1, 1, 2, 2, 2, 3}));
    expectEqual({1, 3, 3, 2, 2}, solution.frequencySort({2, 3, 1, 3, 2}));
    expectEqual({5, -1, 4, 4, -6, -6, 1, 1, 1}, solution.frequencySort({-1, 1, -6, 4, 5, -6, 1, 4, 1}));
}
