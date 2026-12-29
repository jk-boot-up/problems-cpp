#pragma once

#include <bit>
#include <string>
#include <vector>

class BinaryWatch {
public:
    std::vector<std::string> readBinaryWatch(int turnedOn) {
        std::vector<std::string> out;
        for (int h = 0; h < 12; ++h)
            for (int m = 0; m < 60; ++m)
                if (std::popcount(static_cast<unsigned>(h)) + std::popcount(static_cast<unsigned>(m)) == turnedOn)
                    out.push_back(std::to_string(h) + (m < 10 ? std::string(":0") : ":") + std::to_string(m));
        return out;
    }
};
