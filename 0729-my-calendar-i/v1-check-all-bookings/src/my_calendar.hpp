#pragma once

#include <vector>

class MyCalendar {
    std::vector<std::vector<int>> events;

public:
    bool book(int startTime, int endTime) {
        for (const std::vector<int>& e : events)
            if (startTime < e[1] && e[0] < endTime) return false;
        events.push_back({startTime, endTime});
        return true;
    }
};
