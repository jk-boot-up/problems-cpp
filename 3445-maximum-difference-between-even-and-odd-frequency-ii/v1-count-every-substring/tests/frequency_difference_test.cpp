#include "../src/frequency_difference.hpp"

#include "check.hpp"

static FrequencyDifference solution;

TEST(examples) {
    expectEqual(-1, solution.maxDifference("12233", 4));
    expectEqual(1, solution.maxDifference("1122211", 3));
    expectEqual(-1, solution.maxDifference("110", 3));
    expectEqual(1, solution.maxDifference("0012031220143", 5));
}
