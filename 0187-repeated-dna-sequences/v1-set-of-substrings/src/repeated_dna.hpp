#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class RepeatedDNA {
public:
    std::vector<std::string> findRepeatedDnaSequences(const std::string& s) {
        MyHashSet<std::string> seen;
        MyHashSet<std::string> reported;
        std::vector<std::string> out;
        for (int i = 0; i + 10 <= std::ssize(s); ++i) {
            std::string w = s.substr(i, 10);
            if (!seen.insert(w) && reported.insert(w)) out.push_back(w);
        }
        return out;
    }
};
