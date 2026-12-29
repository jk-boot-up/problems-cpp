#include "../src/course_schedule.hpp"

#include "check.hpp"

static CourseSchedule solution;

TEST(examples) {
    expectEqual(3, solution.scheduleCourse({{100, 200}, {200, 1300}, {1000, 1250}, {2000, 3200}}));
    expectEqual(1, solution.scheduleCourse({{1, 2}}));
    expectEqual(0, solution.scheduleCourse({{3, 2}, {4, 3}}));
    expectEqual(4, solution.scheduleCourse({{5, 5}, {4, 6}, {2, 6}, {1, 8}, {3, 10}}));
}
