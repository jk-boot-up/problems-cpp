#pragma once

#include <cctype>
#include <string>
#include <vector>

class SecondLargestDigit {
public:
    int secondHighest(const std::string& s) {
        std::vector<bool> seen(10);
        for (char c : s)
            if (std::isdigit(c)) seen[c - '0'] = true;
        int d = 9, found = 0;
        for (; d >= 0; --d)
            if (seen[d] && ++found == 2) break;
        return d;
    }
};
