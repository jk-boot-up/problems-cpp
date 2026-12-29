#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>

class ReverseParentheses {
public:
    std::string reverseParentheses(const std::string& s) {
        std::string out;
        std::stack<int> starts;
        for (char c : s) {
            if (c == '(') {
                starts.push(std::ssize(out));
            } else if (c == ')') {
                std::reverse(out.begin() + starts.top(), out.end());
                starts.pop();
            } else {
                out += c;
            }
        }
        return out;
    }
};
