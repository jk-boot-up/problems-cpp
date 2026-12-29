#pragma once

#include <string>

class RemoveOuterParentheses {
public:
    std::string removeOuterParentheses(const std::string& s) {
        std::string out;
        int depth = 0;
        for (char c : s) {
            if (c == ')') --depth;
            if (depth > 0) out += c;
            if (c == '(') ++depth;
        }
        return out;
    }
};
