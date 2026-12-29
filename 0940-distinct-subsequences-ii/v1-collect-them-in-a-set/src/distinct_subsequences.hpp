#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class DistinctSubsequences {
public:
    int distinctSubseqII(const std::string& s) {
        MyHashSet<std::string> all;
        all.insert("");
        for (char c : s) {
            std::vector<std::string> longer;
            for (const std::string& t : all) longer.push_back(t + c);
            for (const std::string& t : longer) all.insert(t);
        }
        return (std::ssize(all) - 1) % 1'000'000'007;
    }
};
