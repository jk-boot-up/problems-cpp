#pragma once

#include <string>

class ColoredPieces {
public:
    bool winnerOfGame(const std::string& colors) {
        std::string line = colors;
        for (bool alice = true;; alice = !alice) {
            int at = static_cast<int>(line.find(alice ? std::string("AAA") : "BBB"));
            if (at < 0) return !alice;
            line.erase(at + 1, 1);
        }
    }
};
