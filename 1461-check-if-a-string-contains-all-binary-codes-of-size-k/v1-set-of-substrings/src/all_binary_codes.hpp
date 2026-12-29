#pragma once

#include <iterator>
#include <string>

#include "my_hash_set.hpp"

class AllBinaryCodes {
public:
    bool hasAllCodes(const std::string& s, int k) {
        MyHashSet<std::string> codes;
        for (int i = 0; i + k <= std::ssize(s); ++i) codes.insert(s.substr(i, k));
        return std::ssize(codes) == 1 << k;
    }
};
