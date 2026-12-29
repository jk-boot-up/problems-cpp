#include "../src/sliding_window_maximum.hpp"

#include "check.hpp"

static SlidingWindowMaximum solution;

TEST(example) { expectEqual({3, 3, 5, 5, 6, 7}, solution.maxSlidingWindow({1, 3, -1, -3, 5, 3, 6, 7}, 3)); }

TEST(kOne) { expectEqual({1}, solution.maxSlidingWindow({1}, 1)); }

TEST(decreasing) { expectEqual({5, 4, 3}, solution.maxSlidingWindow({5, 4, 3, 2, 1}, 3)); }
