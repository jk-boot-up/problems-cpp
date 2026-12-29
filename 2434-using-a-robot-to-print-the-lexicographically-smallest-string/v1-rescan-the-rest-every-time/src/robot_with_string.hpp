#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>

class RobotWithString {
public:
    std::string robotWithString(const std::string& s) {
        std::stack<char> stack;
        std::string paper;
        for (int i = 0; i < std::ssize(s); ++i) {
            stack.push(s[i]);
            char min = '{';  // just after 'z'
            for (int j = i + 1; j < std::ssize(s); ++j) min = static_cast<char>(std::min<int>(min, s[j]));
            while (!stack.empty() && stack.top() <= min) {
                paper += stack.top();
                stack.pop();
            }
        }
        return paper;
    }
};
