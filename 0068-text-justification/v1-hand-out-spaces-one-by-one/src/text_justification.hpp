#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class TextJustification {
public:
    std::vector<std::string> fullJustify(const std::vector<std::string>& words, int maxWidth) {
        std::vector<std::string> lines;
        std::vector<std::string> line;
        int letters = 0;
        for (const std::string& word : words) {
            if (letters + std::ssize(line) + std::ssize(word) > maxWidth) {
                int gaps = std::max(1, static_cast<int>(line.size()) - 1);
                for (int i = 0; i < maxWidth - letters; ++i) line[i % gaps] += ' ';
                lines.push_back(join(line, ""));
                line.clear();
                letters = 0;
            }
            line.push_back(word);
            letters += std::ssize(word);
        }
        std::string last = join(line, " ");
        last.resize(maxWidth, ' ');
        lines.push_back(last);
        return lines;
    }
};
