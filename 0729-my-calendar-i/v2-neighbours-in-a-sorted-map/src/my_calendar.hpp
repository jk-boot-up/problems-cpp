#pragma once

#include <iterator>
#include <map>

class MyCalendar {
    std::map<int, int> events;  // start -> end

public:
    bool book(int startTime, int endTime) {
        auto after = events.lower_bound(startTime);  // first event that starts at or after the new one
        if (after != events.end() && after->first < endTime) return false;
        if (after != events.begin() && std::prev(after)->second > startTime) return false;
        events[startTime] = endTime;
        return true;
    }
};
