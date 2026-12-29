#pragma once

#include <string>

class BalancedSplit {
public:
    int balancedStringSplit(const std::string& s) {
        int balance = 0, parts = 0;
        for (char c : s) {
            balance += c == 'L' ? 1 : -1;
            if (balance == 0) ++parts;
        }
        return parts;
    }
};
