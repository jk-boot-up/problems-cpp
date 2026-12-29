#pragma once

#include <iterator>
#include <string>
#include <vector>

class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        int done = 0;
        for (const std::string& word : words) {
            int at = 0;
            for (int i = 0; i < std::ssize(s) && at < std::ssize(word); ++i)
                if (s[i] == word[at]) ++at;
            if (at == std::ssize(word)) ++done;
        }
        return done;
    }
};
