#include "../src/symmetric_integers.hpp"

#include "check.hpp"

static SymmetricIntegers solution;

TEST(examples) {
    expectEqual(9, solution.countSymmetricIntegers(1, 100));
    expectEqual(4, solution.countSymmetricIntegers(1200, 1230));
    expectEqual(624, solution.countSymmetricIntegers(1, 10000));
    expectEqual(493, solution.countSymmetricIntegers(56, 7788));
}
