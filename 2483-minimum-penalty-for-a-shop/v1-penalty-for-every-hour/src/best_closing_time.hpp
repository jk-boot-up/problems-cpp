#pragma once

#include <iterator>
#include <string>

class BestClosingTime {
public:
    int bestClosingTime(const std::string& customers) {
        int n = std::ssize(customers), best = n + 1, hour = 0;
        for (int j = 0; j <= n; ++j) {
            int penalty = 0;
            for (int i = 0; i < n; ++i)
                if (customers[i] == (i < j ? 'N' : 'Y')) ++penalty;
            if (penalty < best) {
                best = penalty;
                hour = j;
            }
        }
        return hour;
    }
};
