#pragma once

#include <algorithm>
#include <string>

class EditDistance {
public:
    int minDistance(const std::string& word1, const std::string& word2) {
        return distance(word1, static_cast<int>(word1.size()), word2, static_cast<int>(word2.size()));
    }

private:
    int distance(const std::string& a, int i, const std::string& b, int j) {
        if (i == 0 || j == 0) return i + j;
        if (a[i - 1] == b[j - 1]) return distance(a, i - 1, b, j - 1);
        int delete_ = distance(a, i - 1, b, j), insert = distance(a, i, b, j - 1),
            replace = distance(a, i - 1, b, j - 1);
        return 1 + std::min(replace, std::min(delete_, insert));
    }
};
