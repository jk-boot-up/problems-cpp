#pragma once

#include <iterator>
#include <optional>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class ScrambleString {
    MyHashMap<std::string, bool> memo;

public:
    bool isScramble(const std::string& s1, const std::string& s2) {
        if (s1 == s2) return true;
        std::string key = s1 + "#" + s2;
        std::optional<bool> cached = memo.get(key);
        if (cached.has_value()) return *cached;
        int n = std::ssize(s1);
        std::vector<int> count(26);
        for (int i = 0; i < n; ++i) {
            ++count[s1[i] - 'a'];
            --count[s2[i] - 'a'];
        }
        bool result = false;
        for (int c : count) {
            if (c != 0) {
                memo[key] = false;
                return false;
            }
        }
        for (int k = 1; k < n && !result; ++k) {
            result = (isScramble(s1.substr(0, k), s2.substr(0, k)) && isScramble(s1.substr(k), s2.substr(k))) ||
                     (isScramble(s1.substr(0, k), s2.substr(n - k)) && isScramble(s1.substr(k), s2.substr(0, n - k)));
        }
        memo[key] = result;
        return result;
    }
};
