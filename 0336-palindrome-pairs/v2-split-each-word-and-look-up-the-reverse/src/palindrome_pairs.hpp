#pragma once

#include <iterator>
#include <optional>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class PalindromePairs {
public:
    std::vector<std::vector<int>> palindromePairs(const std::vector<std::string>& words) {
        MyHashMap<std::string, int> reversed;
        for (int i = 0; i < std::ssize(words); ++i) reversed[std::string(words[i].rbegin(), words[i].rend())] = i;
        std::vector<std::vector<int>> out;
        for (int i = 0; i < std::ssize(words); ++i) {
            const std::string& w = words[i];
            for (int cut = 0; cut <= std::ssize(w); ++cut) {
                if (palindrome(w, 0, cut - 1)) {
                    std::optional<int> j = reversed.get(w.substr(cut));
                    if (j.has_value() && (*j) != i) out.push_back({*j, i});
                }
                if (cut < std::ssize(w) && palindrome(w, cut, static_cast<int>(w.size()) - 1)) {
                    std::optional<int> j = reversed.get(w.substr(0, cut));
                    if (j.has_value() && (*j) != i) out.push_back({i, *j});
                }
            }
        }
        return out;
    }

private:
    bool palindrome(const std::string& s, int i, int j) {
        while (i < j)
            if (s[i++] != s[j--]) return false;
        return true;
    }
};
