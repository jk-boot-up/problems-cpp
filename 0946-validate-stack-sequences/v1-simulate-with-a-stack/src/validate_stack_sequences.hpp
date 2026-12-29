#pragma once

#include <stack>
#include <vector>

class ValidateStackSequences {
public:
    bool validateStackSequences(const std::vector<int>& pushed, const std::vector<int>& popped) {
        std::stack<int> stack;
        int j = 0;
        for (int v : pushed) {
            stack.push(v);
            while (!stack.empty() && stack.top() == popped[j]) {
                stack.pop();
                ++j;
            }
        }
        return stack.empty();
    }
};
