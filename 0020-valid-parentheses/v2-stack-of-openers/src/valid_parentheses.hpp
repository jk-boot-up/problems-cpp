#pragma once

#include <stack>
#include <string>

#include "container_utils.hpp"

class ValidParentheses {
public:
    bool isValid(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            switch (c) {
                case '(': stack.push(')'); break;
                case '[': stack.push(']'); break;
                case '{': stack.push('}'); break;
                default:
                    if (stack.empty() || takeTop(stack) != c) return false;
                    break;
            }
        }
        return stack.empty();
    }
};
