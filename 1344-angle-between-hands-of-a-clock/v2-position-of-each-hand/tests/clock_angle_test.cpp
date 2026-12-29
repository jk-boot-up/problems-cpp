#include "../src/clock_angle.hpp"

#include "check.hpp"

static ClockAngle solution;

TEST(examples) {
    expectNear(165.0, solution.angleClock(12, 30), 1e-5);
    expectNear(75.0, solution.angleClock(3, 30), 1e-5);
    expectNear(7.5, solution.angleClock(3, 15), 1e-5);
    expectNear(0.0, solution.angleClock(12, 0), 1e-5);
    expectNear(76.5, solution.angleClock(1, 57), 1e-5);
}
