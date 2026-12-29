#include "../src/students_unable_to_eat.hpp"

#include "check.hpp"

static StudentsUnableToEat solution;

TEST(examples) {
    expectEqual(0, solution.countStudents({1, 1, 0, 0}, {0, 1, 0, 1}));
    expectEqual(3, solution.countStudents({1, 1, 1, 0, 0, 1}, {1, 0, 0, 0, 1, 1}));
    expectEqual(1, solution.countStudents({0}, {1}));
}
