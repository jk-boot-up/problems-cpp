#include "../src/course_schedule.hpp"

#include "check.hpp"

static CourseSchedule solution;

TEST(possible) {
    expectTrue(solution.canFinish(2, {{1, 0}}));
    expectTrue(solution.canFinish(4, {{1, 0}, {2, 0}, {3, 1}, {3, 2}}));
}

TEST(cycle) {
    expectFalse(solution.canFinish(2, {{1, 0}, {0, 1}}));
    expectFalse(solution.canFinish(3, {{0, 1}, {1, 2}, {2, 0}}));
}

TEST(noPrerequisites) { expectTrue(solution.canFinish(3, {})); }
