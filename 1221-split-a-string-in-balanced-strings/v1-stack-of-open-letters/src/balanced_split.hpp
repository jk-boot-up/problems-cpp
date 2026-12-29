#pragma once

#include <stack>
#include <string>

class BalancedSplit {
public:
    int balancedStringSplit(const std::string& s) {
        std::stack<char> open;
        int parts = 0;
        for (char c : s) {
            if (open.empty() || open.top() == c) open.push(c);
            else open.pop();
            if (open.empty()) ++parts;
        }
        return parts;
    }
};
