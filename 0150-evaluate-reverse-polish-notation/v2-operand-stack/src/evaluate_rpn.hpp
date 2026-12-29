#pragma once

#include <stack>
#include <string>
#include <vector>

class EvaluateRPN {
public:
    int evalRPN(const std::vector<std::string>& tokens) {
        std::stack<int> stack;
        for (const std::string& t : tokens) {
            if (t == "+") {
                const int top = stack.top();
                stack.pop();
                const int top2 = stack.top();
                stack.pop();
                stack.push(top + top2);
            } else if (t == "*") {
                const int top3 = stack.top();
                stack.pop();
                const int top4 = stack.top();
                stack.pop();
                stack.push(top3 * top4);
            } else if (t == "-") {
                int b = stack.top();
                stack.pop();
                int a = stack.top();
                stack.pop();
                stack.push(a - b);
            } else if (t == "/") {
                int b = stack.top();
                stack.pop();
                int a = stack.top();
                stack.pop();
                stack.push(a / b);
            } else {
                stack.push(std::stoi(t));
            }
        }
        const int top5 = stack.top();
        stack.pop();
        return top5;
    }
};
