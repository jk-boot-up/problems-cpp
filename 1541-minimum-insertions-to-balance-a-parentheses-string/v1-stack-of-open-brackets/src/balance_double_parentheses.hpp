#pragma once

#include <iterator>
#include <stack>
#include <string>

class BalanceDoubleParentheses {
public:
    int minInsertions(const std::string& s) {
        std::stack<char> open;
        int inserted = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '(') {
                open.push('(');
                continue;
            }
            if (i + 1 < std::ssize(s) && s[i + 1] == ')') ++i;
            else ++inserted;
            if (open.empty()) ++inserted;
            else open.pop();
        }
        return inserted + 2 * std::ssize(open);
    }
};
