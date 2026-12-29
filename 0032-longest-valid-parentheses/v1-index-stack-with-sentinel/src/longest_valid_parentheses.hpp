#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>

class LongestValidParentheses {
public:
    int longestValidParentheses(const std::string& s) {
        std::stack<int> stack;
        stack.push(-1);
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '(') {
                stack.push(i);
            } else {
                stack.pop();
                if (stack.empty()) stack.push(i);
                else best = std::max(best, i - stack.top());
            }
        }
        return best;
    }
};
