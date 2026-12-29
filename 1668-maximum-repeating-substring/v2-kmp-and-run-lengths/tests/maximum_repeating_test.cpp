#include "../src/maximum_repeating.hpp"

#include "check.hpp"

static MaximumRepeating solution;

TEST(examples) {
    expectEqual(2, solution.maxRepeating("ababc", "ab"));
    expectEqual(1, solution.maxRepeating("ababc", "ba"));
    expectEqual(0, solution.maxRepeating("ababc", "ac"));
    expectEqual(5, solution.maxRepeating("aaabaaaabaaabaaaabaaaabaaaabaaaaba", "aaaba"));
    expectEqual(3, solution.maxRepeating("baaab", "a"));
}
