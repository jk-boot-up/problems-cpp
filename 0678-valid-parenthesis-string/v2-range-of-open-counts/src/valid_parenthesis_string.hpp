#pragma once

#include <algorithm>
#include <string>

class ValidParenthesisString {
public:
    bool checkValidString(const std::string& s) {
        int lo = 0, hi = 0;
        for (char c : s) {
            if (c == '(') {
                ++lo;
                ++hi;
            } else if (c == ')') {
                --lo;
                --hi;
            } else {
                --lo;
                ++hi;
            }
            if (hi < 0) return false;
            lo = std::max(lo, 0);
        }
        return lo == 0;
    }
};
