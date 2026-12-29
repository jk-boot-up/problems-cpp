#pragma once

#include <iterator>
#include <string>

class RemoveOuterParentheses {
public:
    std::string removeOuterParentheses(const std::string& s) {
        std::string out;
        for (int from = 0, i = 0, balance = 0; i < std::ssize(s); ++i) {
            balance += s[i] == '(' ? 1 : -1;
            if (balance > 0) continue;
            out.append(s, from + 1, i - from - 1);
            from = i + 1;
        }
        return out;
    }
};
