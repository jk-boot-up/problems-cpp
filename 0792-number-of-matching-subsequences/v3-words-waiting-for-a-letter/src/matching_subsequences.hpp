#pragma once

#include <deque>
#include <iterator>
#include <string>
#include <utility>
#include <vector>

class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        std::vector<std::deque<std::vector<int>>> waiting;  // word and position
        for (int i = 0; i < 26; ++i) waiting.emplace_back();
        for (int w = 0; w < std::ssize(words); ++w) waiting[words[w][0] - 'a'].push_back({w, 0});
        int done = 0;
        for (char c : s) {
            std::deque<std::vector<int>>& bucket = waiting[c - 'a'];
            for (int left = std::ssize(bucket); left > 0; --left) {
                std::vector<int> e = std::move(bucket.front());
                bucket.pop_front();
                const std::string& word = words[e[0]];
                if (++e[1] == std::ssize(word)) ++done;
                else waiting[word[e[1]] - 'a'].push_back(e);
            }
        }
        return done;
    }
};
