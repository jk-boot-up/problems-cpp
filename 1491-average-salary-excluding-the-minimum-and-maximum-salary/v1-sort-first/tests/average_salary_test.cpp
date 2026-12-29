#include "../src/average_salary.hpp"

#include "check.hpp"

static AverageSalary solution;

TEST(examples) {
    expectNear(2500.0, solution.average({4000, 3000, 1000, 2000}), 1e-9);
    expectNear(2000.0, solution.average({1000, 2000, 3000}), 1e-9);
    expectNear(3500.0, solution.average({6000, 5000, 4000, 3000, 2000, 1000}), 1e-9);
}
