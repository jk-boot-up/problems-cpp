#pragma once

#include <string>

#include "string_utils.hpp"

class HamsterFoodBuckets {
public:
    int minimumBuckets(const std::string& hamsters) {
        std::string s = std::string("H") + hamsters + "H";  // a border is like a hamster
        if (s.find("HHH") != std::string::npos) return -1;
        std::string shared = replaceAll(hamsters, "H.H", "B");
        int buckets = 0;
        for (char c : shared)
            if (c != '.') ++buckets;
        return buckets;
    }
};
