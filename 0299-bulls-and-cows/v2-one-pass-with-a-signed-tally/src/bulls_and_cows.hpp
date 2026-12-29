#pragma once

#include <iterator>
#include <string>
#include <vector>

class BullsAndCows {
public:
    std::string getHint(const std::string& secret, const std::string& guess) {
        int bulls = 0, cows = 0;
        std::vector<int> tally(10);
        for (int i = 0; i < std::ssize(secret); ++i) {
            int s = secret[i] - '0', g = guess[i] - '0';
            if (s == g) {
                ++bulls;
                continue;
            }
            if (tally[s]++ < 0) ++cows;
            if (tally[g]-- > 0) ++cows;
        }
        return std::to_string(bulls) + "A" + std::to_string(cows) + "B";
    }
};
