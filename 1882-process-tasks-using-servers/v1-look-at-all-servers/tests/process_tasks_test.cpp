#include "../src/process_tasks.hpp"

#include "check.hpp"

static ProcessTasks solution;

TEST(examples) {
    expectEqual({2, 2, 0, 2, 1, 2}, solution.assignTasks({3, 3, 2}, {1, 2, 3, 2, 1, 2}));
    expectEqual({1, 4, 1, 4, 1, 3, 2}, solution.assignTasks({5, 1, 4, 3, 2}, {2, 1, 2, 4, 5, 2, 1}));
    expectEqual({0, 0, 0}, solution.assignTasks({7}, {5, 5, 5}));
}
