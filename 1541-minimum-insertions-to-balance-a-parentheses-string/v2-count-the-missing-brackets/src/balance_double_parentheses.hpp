#pragma once

#include <string>

class BalanceDoubleParentheses {
public:
    int minInsertions(const std::string& s) {
        int inserted = 0, needed = 0;
        for (char c : s) {
            if (c == '(') {
                if (needed % 2 == 1) {
                    ++inserted;
                    --needed;
                }
                needed += 2;
            } else if (--needed < 0) {
                ++inserted;
                needed = 1;
            }
        }
        return inserted + needed;
    }
};
