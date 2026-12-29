#pragma once

#include <stack>
#include <string>
#include <utility>
#include <vector>

#include "string_utils.hpp"

class ExclusiveTime {
public:
    std::vector<int> exclusiveTime(int n, const std::vector<std::string>& logs) {
        std::vector<int> time(n);
        std::stack<std::vector<int>> calls;
        for (const std::string& line : logs) {
            std::vector<std::string> p = split(line, ':');
            int id = std::stoi(p[0]), t = std::stoi(p[2]);
            if (p[1] == "start") calls.push({id, t});
            else {
                int duration = t - std::move(calls.top())[1] + 1;
                calls.pop();
                time[id] += duration;
                if (!calls.empty()) time[calls.top()[0]] -= duration;
            }
        }
        return time;
    }
};
