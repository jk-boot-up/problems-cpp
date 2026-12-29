#pragma once

#include <algorithm>
#include <vector>

class ATM {
    inline static const std::vector<int> VALUE = {20, 50, 100, 200, 500};
    std::vector<long long> stock = std::vector<long long>(5);

public:
    void deposit(const std::vector<int>& banknotesCount) {
        for (int i = 0; i < 5; ++i) stock[i] += banknotesCount[i];
    }

    std::vector<int> withdraw(int amount) {
        std::vector<int> notes(5);
        for (int i = 4; i >= 0; --i) {
            notes[i] = static_cast<int>(std::min<long long>(stock[i], amount / VALUE[i]));
            amount -= notes[i] * VALUE[i];
        }
        if (amount > 0) return {-1};
        for (int i = 0; i < 5; ++i) stock[i] -= notes[i];
        return notes;
    }
};
