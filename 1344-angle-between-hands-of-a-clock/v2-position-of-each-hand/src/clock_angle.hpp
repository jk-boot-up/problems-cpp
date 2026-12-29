#pragma once

#include <algorithm>
#include <cstdlib>

class ClockAngle {
public:
    double angleClock(int hour, int minutes) {
        double minuteHand = minutes * 6, hourHand = hour % 12 * 30 + minutes * 0.5;
        double diff = std::abs(hourHand - minuteHand);
        return std::min(diff, 360 - diff);
    }
};
