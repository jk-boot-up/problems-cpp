#pragma once

#include <iterator>
#include <string>

class MinSwapsBalanced {
public:
    int minSwaps(const std::string& s) {
        std::string c = s;
        int swaps = 0, balance = 0, right = std::ssize(c) - 1;
        for (int i = 0; i < std::ssize(c); ++i) {
            balance += c[i] == '[' ? 1 : -1;
            if (balance >= 0) continue;
            while (c[right] != '[') --right;
            c[i] = '[';
            c[right] = ']';
            ++swaps;
            balance = 1;
        }
        return swaps;
    }
};
