#pragma once

#include <string>

#include "string_utils.hpp"

class RearrangeBinaryString {
public:
    int secondsToRemoveOccurrences(std::string s) {
        int time = 0;
        for (; s.find("01") != std::string::npos; ++time) s = replaceAll(s, "01", "10");
        return time;
    }
};
