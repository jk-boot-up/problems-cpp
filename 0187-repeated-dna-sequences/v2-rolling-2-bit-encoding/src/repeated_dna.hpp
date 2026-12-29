#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class RepeatedDNA {
public:
    std::vector<std::string> findRepeatedDnaSequences(const std::string& s) {
        std::vector<int> code(128);
        code['C'] = 1;
        code['G'] = 2;
        code['T'] = 3;
        int mask = (1 << 20) - 1, h = 0;
        MyHashSet<int> seen;
        MyHashSet<int> reported;
        std::vector<std::string> out;
        for (int i = 0; i < std::ssize(s); ++i) {
            h = ((h << 2) | code[s[i]]) & mask;
            if (i >= 9 && !seen.insert(h) && reported.insert(h)) out.push_back(s.substr(i - 9, 10));
        }
        return out;
    }
};
