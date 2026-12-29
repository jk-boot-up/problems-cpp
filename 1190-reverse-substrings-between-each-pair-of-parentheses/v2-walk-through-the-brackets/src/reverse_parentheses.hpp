#pragma once

#include <cctype>
#include <iterator>
#include <stack>
#include <string>
#include <vector>

class ReverseParentheses {
public:
    std::string reverseParentheses(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> partner(n);
        std::stack<int> open;
        for (int i = 0; i < n; ++i) {
            if (s[i] == '(') open.push(i);
            if (s[i] == ')') {
                partner[i] = open.top();
                open.pop();
                partner[partner[i]] = i;
            }
        }
        std::string out;
        for (int i = 0, step = 1; i < n; i += step) {
            if (std::isalpha(s[i])) out += s[i];
            else {
                i = partner[i];
                step = -step;
            }
        }
        return out;
    }
};
