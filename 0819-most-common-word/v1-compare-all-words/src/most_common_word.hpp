#pragma once

#include <algorithm>
#include <cctype>
#include <string>
#include <vector>

class MostCommonWord {
public:
    std::string mostCommonWord(const std::string& paragraph, const std::vector<std::string>& banned) {
        std::vector<std::string> words(1);
        for (char c : paragraph) {
            if (std::isalpha(c)) words.back() += static_cast<char>(std::tolower(c));
            else if (!words.back().empty()) words.emplace_back();
        }
        std::string best;
        int most = 0;
        for (const std::string& w : words) {
            if (w.empty() || std::find(banned.begin(), banned.end(), w) != banned.end()) continue;
            int count = static_cast<int>(std::count(words.begin(), words.end(), w));
            if (count > most) {
                most = count;
                best = w;
            }
        }
        return best;
    }
};
