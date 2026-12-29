#include "../src/max_frequency_elements.hpp"

#include "check.hpp"

static MaxFrequencyElements solution;

TEST(examples) {
    expectEqual(4, solution.maxFrequencyElements({1, 2, 2, 3, 1, 4}));
    expectEqual(5, solution.maxFrequencyElements({1, 2, 3, 4, 5}));
    expectEqual(3, solution.maxFrequencyElements({7, 7, 7, 1}));
}
