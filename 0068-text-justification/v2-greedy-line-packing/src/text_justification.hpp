#pragma once

#include <iterator>
#include <string>
#include <vector>

class TextJustification {
public:
    std::vector<std::string> fullJustify(const std::vector<std::string>& words, int maxWidth) {
        std::vector<std::string> lines;
        int i = 0;
        while (i < std::ssize(words)) {
            int j = i, letters = 0;
            while (j < std::ssize(words) && letters + std::ssize(words[j]) + (j - i) <= maxWidth) {
                letters += std::ssize(words[j]);
                ++j;
            }
            std::string sb;
            int gaps = j - i - 1;
            if (j == std::ssize(words) || gaps == 0) {
                for (int k = i; k < j; ++k) {
                    if (k > i) sb += ' ';
                    sb += words[k];
                }
                sb += std::string(maxWidth - std::ssize(sb), ' ');
            } else {
                int spaces = maxWidth - letters;
                for (int k = i; k < j; ++k) {
                    sb += words[k];
                    if (k < j - 1) {
                        int g = k - i;
                        sb += std::string(spaces / gaps + (g < spaces % gaps ? 1 : 0), ' ');
                    }
                }
            }
            lines.push_back(sb);
            i = j;
        }
        return lines;
    }
};
