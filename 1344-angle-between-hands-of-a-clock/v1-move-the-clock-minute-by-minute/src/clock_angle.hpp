#pragma once

#include <algorithm>
#include <cstdlib>

class ClockAngle {
public:
    double angleClock(int hour, int minutes) {
        int minuteHand = 0, hourHand = 0;  // in half degrees
        for (int i = 0; i < 60 * hour + minutes; ++i) {
            minuteHand = (minuteHand + 12) % 720;
            hourHand = (hourHand + 1) % 720;
        }
        int diff = std::abs(hourHand - minuteHand);
        return std::min(diff, 720 - diff) / 2.0;
    }
};
