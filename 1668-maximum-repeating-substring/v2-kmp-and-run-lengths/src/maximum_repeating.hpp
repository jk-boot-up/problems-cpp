#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class MaximumRepeating {
public:
    int maxRepeating(const std::string& sequence, const std::string& word) {
        int m = std::ssize(word), best = 0;
        std::vector<int> border(m);
        std::vector<int> run(sequence.size() + 1);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && word[i] != word[k]) k = border[k - 1];
            if (word[i] == word[k]) ++k;
            border[i] = k;
        }
        for (int end = 1, k = 0; end <= std::ssize(sequence); ++end) {
            char c = sequence[end - 1];
            while (k > 0 && (k == m || c != word[k])) k = border[k - 1];
            if (c == word[k]) ++k;
            if (k == m) run[end] = run[end - m] + 1;
            best = std::max(best, run[end]);
        }
        return best;
    }
};
