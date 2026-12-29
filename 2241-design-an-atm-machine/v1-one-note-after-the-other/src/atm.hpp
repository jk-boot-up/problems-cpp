#pragma once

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
            while (amount >= VALUE[i] && stock[i] > 0) {
                amount -= VALUE[i];
                --stock[i];
                ++notes[i];
            }
        }
        if (amount == 0) return notes;
        for (int i = 0; i < 5; ++i) stock[i] += notes[i];  // put everything back
        return {-1};
    }
};
