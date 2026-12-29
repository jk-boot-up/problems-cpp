#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class SimpleBankSystem {
    MyHashMap<int, long long> accounts;

public:
    explicit SimpleBankSystem(const std::vector<long long>& balance) {
        for (int i = 0; i < std::ssize(balance); ++i) accounts[i + 1] = balance[i];
    }

    bool transfer(int account1, int account2, long long money) {
        return accounts.contains(account2) && withdraw(account1, money) && deposit(account2, money);
    }

    bool deposit(int account, long long money) {
        if (!accounts.contains(account)) return false;
        accounts[account] = accounts.at(account) + money;
        return true;
    }

    bool withdraw(int account, long long money) {
        if (!accounts.contains(account) || accounts.at(account) < money) return false;
        accounts[account] = accounts.at(account) - money;
        return true;
    }
};
