#pragma once

#include <iterator>
#include <vector>

class DailyTemperatures {
public:
    std::vector<int> dailyTemperatures(const std::vector<int>& temperatures) {
        int n = std::ssize(temperatures);
        std::vector<int> wait(n);
        for (int day = 0; day < n; ++day) {
            int next = day + 1;
            while (next < n && temperatures[next] <= temperatures[day]) ++next;
            if (next < n) wait[day] = next - day;
        }
        return wait;
    }
};
