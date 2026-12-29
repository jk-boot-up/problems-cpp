#pragma once

#include <iterator>
#include <vector>

class SimpleBankSystem {
    std::vector<long long> balance;

public:
    explicit SimpleBankSystem(const std::vector<long long>& balance) { this->balance = balance; }

    bool transfer(int account1, int account2, long long money) {
        return exists(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    bool deposit(int account, long long money) {
        if (!exists(account)) return false;
        balance[account - 1] += money;
        return true;
    }

    bool withdraw(int account, long long money) {
        if (!exists(account) || balance[account - 1] < money) return false;
        balance[account - 1] -= money;
        return true;
    }

private:
    bool exists(int account) { return account >= 1 && account <= std::ssize(balance); }
};
