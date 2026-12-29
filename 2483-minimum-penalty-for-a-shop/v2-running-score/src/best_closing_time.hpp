#pragma once

#include <iterator>
#include <string>

class BestClosingTime {
public:
    int bestClosingTime(const std::string& customers) {
        int score = 0, best = 0, hour = 0;
        for (int i = 0; i < std::ssize(customers); ++i) {
            score += customers[i] == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                hour = i + 1;
            }
        }
        return hour;
    }
};
