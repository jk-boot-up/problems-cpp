#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class SubstringConcatenation {
public:
    std::vector<int> findSubstring(const std::string& s, const std::vector<std::string>& words) {
        std::vector<int> out;
        int L = std::ssize(words[0]), k = std::ssize(words), n = std::ssize(s);
        MyHashMap<std::string, int> need;
        for (const std::string& w : words) ++need[w];
        for (int offset = 0; offset < L; ++offset) {
            MyHashMap<std::string, int> have;
            int left = offset, count = 0;
            for (int right = offset; right + L <= n; right += L) {
                std::string w = s.substr(right, L);
                if (!need.contains(w)) {
                    have.clear();
                    count = 0;
                    left = right + L;
                    continue;
                }
                ++have[w];
                ++count;
                while (have.at(w) > need.at(w)) {
                    --have[s.substr(left, L)];
                    left += L;
                    --count;
                }
                if (count == k) {
                    out.push_back(left);
                    --have[s.substr(left, L)];
                    left += L;
                    --count;
                }
            }
        }
        std::sort(out.begin(), out.end());
        return out;
    }
};
