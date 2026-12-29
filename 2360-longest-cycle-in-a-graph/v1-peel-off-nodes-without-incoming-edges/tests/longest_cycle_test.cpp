#include "../src/longest_cycle.hpp"

#include "check.hpp"

static LongestCycle solution;

TEST(examples) {
    expectEqual(3, solution.longestCycle({3, 3, 4, 2, 3}));
    expectEqual(-1, solution.longestCycle({2, -1, 3, 1}));
    expectEqual(4, solution.longestCycle({1, 0, 3, 4, 5, 2}));
}
