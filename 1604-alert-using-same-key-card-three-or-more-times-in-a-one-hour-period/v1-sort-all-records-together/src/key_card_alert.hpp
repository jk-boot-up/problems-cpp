#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class KeyCardAlert {
public:
    std::vector<std::string> alertNames(const std::vector<std::string>& keyName,
                                        const std::vector<std::string>& keyTime) {
        std::vector<std::vector<std::string>> uses(keyName.size());
        for (int i = 0; i < std::ssize(uses); ++i) uses[i] = {keyName[i], keyTime[i]};
        std::stable_sort(uses.begin(), uses.end(),
                         [](const std::vector<std::string>& a, const std::vector<std::string>& b) {
                             if (a[0] != b[0]) return a[0] < b[0];
                             return a[1] < b[1];
                         });
        std::vector<std::string> out;
        for (int i = 2; i < std::ssize(uses); ++i) {
            std::string name = uses[i][0];
            if (name != uses[i - 2][0] || (!out.empty() && out.back() == name)) continue;
            if (minute(uses[i][1]) - minute(uses[i - 2][1]) <= 60) out.push_back(name);
        }
        return out;
    }

private:
    int minute(const std::string& t) { return 60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3)); }
};
