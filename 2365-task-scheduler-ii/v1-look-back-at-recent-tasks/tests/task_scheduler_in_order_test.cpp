#include "../src/task_scheduler_in_order.hpp"

#include "check.hpp"

static TaskSchedulerInOrder solution;

TEST(examples) {
    expectEqual(9LL, solution.taskSchedulerII({1, 2, 1, 2, 3, 1}, 3));
    expectEqual(6LL, solution.taskSchedulerII({5, 8, 8, 5}, 2));
    expectEqual(3LL, solution.taskSchedulerII({1, 2, 3}, 1));
    expectEqual(7LL, solution.taskSchedulerII({4, 4, 4}, 2));
}
