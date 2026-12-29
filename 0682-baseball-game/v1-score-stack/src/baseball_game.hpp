#pragma once

#include <deque>
#include <string>
#include <vector>

class BaseballGame {
public:
    int calPoints(const std::vector<std::string>& operations) {
        std::deque<int> stack;
        for (const std::string& op : operations) {
            if (op == "+") {
                int top = stack.front();
                stack.pop_front();
                int second = stack.front();
                stack.push_front(top);
                stack.push_front(top + second);
            } else if (op == "D") {
                stack.push_front(2 * stack.front());
            } else if (op == "C") {
                stack.pop_front();
            } else {
                stack.push_front(std::stoi(op));
            }
        }
        int sum = 0;
        for (int x : stack) sum += x;
        return sum;
    }
};
