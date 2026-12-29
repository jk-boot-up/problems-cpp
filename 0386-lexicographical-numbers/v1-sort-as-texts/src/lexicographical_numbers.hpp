#pragma once

#include <algorithm>
#include <string>
#include <vector>

class LexicographicalNumbers {
public:
    std::vector<int> lexicalOrder(int n) {
        std::vector<std::string> texts(n);
        for (int i = 0; i < n; ++i) texts[i] = std::to_string(i + 1);
        std::sort(texts.begin(), texts.end());
        std::vector<int> out;
        for (const std::string& text : texts) out.push_back(std::stoi(text));
        return out;
    }
};
