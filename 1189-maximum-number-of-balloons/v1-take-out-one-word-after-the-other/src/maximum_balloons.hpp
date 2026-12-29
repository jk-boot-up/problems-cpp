#pragma once

#include <string>

class MaximumBalloons {
public:
    int maxNumberOfBalloons(const std::string& text) {
        std::string letters = text;
        for (int words = 0;; ++words) {
            for (char c : std::string("balloon")) {
                int i = static_cast<int>(letters.find(std::string(1, c)));
                if (i < 0) return words;
                letters.erase(i, 1);
            }
        }
    }
};
