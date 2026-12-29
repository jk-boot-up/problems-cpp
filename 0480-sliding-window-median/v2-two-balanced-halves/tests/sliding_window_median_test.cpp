#include "../src/sliding_window_median.hpp"

#include <vector>

#include "check.hpp"

static SlidingWindowMedian solution;

TEST(examples) {
    expectNear(std::vector<double>{1, -1, -1, 3, 5, 6}, solution.medianSlidingWindow({1, 3, -1, -3, 5, 3, 6, 7}, 3),
               1e-5);
    expectNear(std::vector<double>{2, 3, 3, 3, 2, 3, 2}, solution.medianSlidingWindow({1, 2, 3, 4, 2, 3, 1, 4, 2}, 3),
               1e-5);
    expectNear(std::vector<double>{2147483647.0}, solution.medianSlidingWindow({2147483647, 2147483647}, 2), 1e-5);
    expectNear(std::vector<double>{1.5, 2.5, 3.5}, solution.medianSlidingWindow({1, 2, 3, 4}, 2), 1e-5);
    expectNear(std::vector<double>{5, 1, 9}, solution.medianSlidingWindow({5, 1, 9}, 1), 1e-5);
}
