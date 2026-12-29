#include "../src/single_threaded_cpu.hpp"

#include "check.hpp"

static SingleThreadedCpu solution;

TEST(examples) {
    expectEqual({0, 2, 3, 1}, solution.getOrder({{1, 2}, {2, 4}, {3, 2}, {4, 1}}));
    expectEqual({4, 3, 2, 0, 1}, solution.getOrder({{7, 10}, {7, 12}, {7, 5}, {7, 4}, {7, 2}}));
    expectEqual({1, 0}, solution.getOrder({{20, 1}, {1, 2}}));
}
