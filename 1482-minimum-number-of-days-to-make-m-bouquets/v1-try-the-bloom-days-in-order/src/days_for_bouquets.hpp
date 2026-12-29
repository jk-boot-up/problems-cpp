#pragma once

#include <algorithm>
#include <vector>

class DaysForBouquets {
public:
    int minDays(const std::vector<int>& bloomDay, int m, int k) {
        std::vector<int> days = bloomDay;
        std::sort(days.begin(), days.end());
        for (int day : days) {
            int made = 0, row = 0;
            for (int d : bloomDay) {
                row = d <= day ? row + 1 : 0;
                if (row == k) {
                    ++made;
                    row = 0;
                }
            }
            if (made >= m) return day;
        }
        return -1;
    }
};
