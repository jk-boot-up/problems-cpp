#pragma once

#include <iterator>
#include <stack>
#include <vector>

class DailyTemperatures {
public:
    std::vector<int> dailyTemperatures(const std::vector<int>& temperatures) {
        std::vector<int> answer(temperatures.size());
        std::stack<int> stack;
        for (int i = 0; i < std::ssize(temperatures); ++i) {
            while (!stack.empty() && temperatures[stack.top()] < temperatures[i]) {
                int j = stack.top();
                stack.pop();
                answer[j] = i - j;
            }
            stack.push(i);
        }
        return answer;
    }
};
