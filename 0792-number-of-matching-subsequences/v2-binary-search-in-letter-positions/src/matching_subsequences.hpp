#pragma once

#include <iterator>
#include <numeric>
#include <string>
#include <vector>

class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        std::vector<std::vector<int>> places(26);
        for (int i = 0; i < std::ssize(s); ++i) places[s[i] - 'a'].push_back(i);
        int done = 0;
        for (const std::string& word : words) {
            int last = -1;
            for (int k = 0; k < std::ssize(word) && last < std::ssize(s); ++k) {
                const std::vector<int>& list = places[word[k] - 'a'];
                int lo = 0, hi = std::ssize(list);
                while (lo < hi) {
                    int mid = std::midpoint(lo, hi);
                    if (list[mid] > last) hi = mid;
                    else lo = mid + 1;
                }
                last = lo == std::ssize(list) ? static_cast<int>(s.size()) : list[lo];
            }
            if (last < std::ssize(s)) ++done;
        }
        return done;
    }
};
