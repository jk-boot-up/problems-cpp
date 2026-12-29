#include "../src/perfect_number.hpp"

#include "check.hpp"

static PerfectNumber solution;

TEST(examples) {
    expectTrue(solution.checkPerfectNumber(28));
    expectFalse(solution.checkPerfectNumber(7));
    expectTrue(solution.checkPerfectNumber(6));
    expectFalse(solution.checkPerfectNumber(1));
    expectTrue(solution.checkPerfectNumber(33550336));
    expectFalse(solution.checkPerfectNumber(99999999));
}
