#pragma once

#include <iterator>
#include <string>
#include <vector>

class BullsAndCows {
public:
    std::string getHint(const std::string& secret, const std::string& guess) {
        int n = std::ssize(secret), bulls = 0, cows = 0;
        std::vector<bool> used(n);
        for (int i = 0; i < n; ++i)
            if (secret[i] == guess[i]) {
                used[i] = true;
                ++bulls;
            }
        for (int i = 0; i < n; ++i) {
            if (secret[i] == guess[i]) continue;
            int j = 0;
            while (j < n && (used[j] || secret[j] != guess[i])) ++j;
            if (j == n) continue;
            used[j] = true;
            ++cows;
        }
        return std::to_string(bulls) + "A" + std::to_string(cows) + "B";
    }
};
