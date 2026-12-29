#include "../src/parallel_courses_iii.hpp"

#include "check.hpp"

static ParallelCoursesIII solution;

TEST(examples) {
    expectEqual(8, solution.minimumTime(3, {{1, 3}, {2, 3}}, {3, 2, 5}));
    expectEqual(12, solution.minimumTime(5, {{1, 5}, {2, 5}, {3, 5}, {3, 4}, {4, 5}}, {1, 2, 3, 4, 5}));
    expectEqual(7, solution.minimumTime(1, {}, {7}));
}
