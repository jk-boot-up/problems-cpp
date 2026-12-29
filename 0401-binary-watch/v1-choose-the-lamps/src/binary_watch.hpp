#pragma once

#include <iterator>
#include <string>
#include <vector>

class BinaryWatch {
    inline static const std::vector<int> LAMPS = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};

public:
    std::vector<std::string> readBinaryWatch(int turnedOn) {
        std::vector<std::string> out;
        choose(0, turnedOn, 0, 0, out);
        return out;
    }

private:
    void choose(int from, int left, int hour, int minute, std::vector<std::string>& out) {
        if (hour > 11 || minute > 59) return;
        if (left == 0) {
            out.push_back(std::to_string(hour) + (minute < 10 ? ":0" : ":") + std::to_string(minute));
            return;
        }
        for (int i = from; i < std::ssize(LAMPS); ++i) {
            if (i < 4) choose(i + 1, left - 1, hour + LAMPS[i], minute, out);
            else choose(i + 1, left - 1, hour, minute + LAMPS[i], out);
        }
    }
};
