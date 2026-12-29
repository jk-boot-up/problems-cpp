#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class WordBreak {
public:
    bool wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        MyHashSet<std::string> words;
        int maxLen = 0;
        for (const std::string& w : wordDict) {
            words.insert(w);
            maxLen = std::max(maxLen, static_cast<int>(w.size()));
        }
        std::vector<bool> ok(s.size() + 1);
        ok[0] = true;
        for (int i = 1; i <= std::ssize(s); ++i) {
            for (int j = i - 1; j >= std::max(0, i - maxLen); --j) {
                if (ok[j] && words.contains(s.substr(j, i - j))) {
                    ok[i] = true;
                    break;
                }
            }
        }
        return ok[std::ssize(s)];
    }
};
