#pragma once

#include <stack>
#include <string>
#include <vector>

#include "string_utils.hpp"

class ExclusiveTime {
public:
    std::vector<int> exclusiveTime(int n, const std::vector<std::string>& logs) {
        std::vector<int> time(n);
        std::stack<int> stack;
        int from = 0;
        for (const std::string& line : logs) {
            std::vector<std::string> p = split(line, ':');
            int id = std::stoi(p[0]), t = std::stoi(p[2]);
            if (p[1] == "start") {
                if (!stack.empty()) time[stack.top()] += t - from;
                stack.push(id);
                from = t;
            } else {
                time[stack.top()] += t - from + 1;
                stack.pop();
                from = t + 1;
            }
        }
        return time;
    }
};
