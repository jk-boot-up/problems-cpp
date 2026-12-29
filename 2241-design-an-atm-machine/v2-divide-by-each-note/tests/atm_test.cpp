#include "../src/atm.hpp"

#include "check.hpp"

TEST(examples) {
    ATM atm;
    atm.deposit({0, 0, 1, 2, 1});
    expectEqual({0, 0, 1, 0, 1}, atm.withdraw(600));
    atm.deposit({0, 1, 0, 1, 1});
    expectEqual({-1}, atm.withdraw(600));
    expectEqual({0, 1, 0, 0, 1}, atm.withdraw(550));
}
