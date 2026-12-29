#include "../src/simple_bank_system.hpp"

#include "check.hpp"

TEST(examples) {
    SimpleBankSystem bank({10, 100, 20, 50, 30});
    expectTrue(bank.withdraw(3, 10));
    expectTrue(bank.transfer(5, 1, 20));
    expectTrue(bank.deposit(5, 20));
    expectFalse(bank.transfer(3, 4, 15));
    expectFalse(bank.withdraw(10, 50));
    expectFalse(bank.transfer(2, 9, 100));
    expectTrue(bank.withdraw(2, 100));
}
