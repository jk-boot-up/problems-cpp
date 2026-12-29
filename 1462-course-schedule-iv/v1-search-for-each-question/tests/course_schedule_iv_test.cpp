#include "../src/course_schedule_iv.hpp"

#include "check.hpp"

static CourseScheduleIV solution;

TEST(examples) {
    expectEqual({false, true}, solution.checkIfPrerequisite(2, {{1, 0}}, {{0, 1}, {1, 0}}));
    expectEqual({false, false}, solution.checkIfPrerequisite(2, {}, {{1, 0}, {0, 1}}));
    expectEqual({true, true}, solution.checkIfPrerequisite(3, {{1, 2}, {1, 0}, {2, 0}}, {{1, 0}, {1, 2}}));
    expectEqual({true, false}, solution.checkIfPrerequisite(4, {{0, 1}, {1, 2}, {2, 3}}, {{0, 3}, {3, 0}}));
}
