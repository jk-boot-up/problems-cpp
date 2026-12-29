#pragma once

#include <iterator>
#include <stack>
#include <string>

class MinAddParentheses {
public:
    int minAddToMakeValid(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            if (c == ')' && !stack.empty() && stack.top() == '(') stack.pop();
            else stack.push(c);
        }
        return std::ssize(stack);
    }
};
