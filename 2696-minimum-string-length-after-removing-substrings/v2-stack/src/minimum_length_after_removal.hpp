#pragma once

#include <iterator>
#include <stack>
#include <string>

class MinimumLengthAfterRemoval {
public:
    int minLength(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            bool pair = !stack.empty() && ((c == 'B' && stack.top() == 'A') || (c == 'D' && stack.top() == 'C'));
            if (pair) stack.pop();
            else stack.push(c);
        }
        return std::ssize(stack);
    }
};
