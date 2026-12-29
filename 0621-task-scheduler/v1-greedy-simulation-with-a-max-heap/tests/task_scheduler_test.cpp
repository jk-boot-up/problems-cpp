#include "../src/task_scheduler.hpp"

#include "check.hpp"

static TaskScheduler solution;

TEST(examples) {
    expectEqual(8, solution.leastInterval("AAABBB", 2));
    expectEqual(6, solution.leastInterval("ACABDB", 1));
    expectEqual(10, solution.leastInterval("AAABBB", 3));
    expectEqual(6, solution.leastInterval("AAABBB", 0));
}
