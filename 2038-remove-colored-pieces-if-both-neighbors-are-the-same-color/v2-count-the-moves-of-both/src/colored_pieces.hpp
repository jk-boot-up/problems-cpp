#pragma once

#include <iterator>
#include <string>

class ColoredPieces {
public:
    bool winnerOfGame(const std::string& colors) {
        int difference = 0;
        for (int i = 1; i + 1 < std::ssize(colors); ++i) {
            char c = colors[i];
            if (c == colors[i - 1] && c == colors[i + 1]) difference += c == 'A' ? 1 : -1;
        }
        return difference > 0;
    }
};
