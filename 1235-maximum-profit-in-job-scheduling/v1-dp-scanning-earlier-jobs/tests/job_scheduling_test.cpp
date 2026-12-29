#include "../src/job_scheduling.hpp"

#include "check.hpp"

static JobScheduling solution;

TEST(examples) {
    expectEqual(120, solution.jobScheduling({1, 2, 3, 3}, {3, 4, 5, 6}, {50, 10, 40, 70}));
    expectEqual(150, solution.jobScheduling({1, 2, 3, 4, 6}, {3, 5, 10, 6, 9}, {20, 20, 100, 70, 60}));
    expectEqual(6, solution.jobScheduling({1, 1, 1}, {2, 3, 4}, {5, 6, 4}));
    expectEqual(7, solution.jobScheduling({1}, {9}, {7}));
}
