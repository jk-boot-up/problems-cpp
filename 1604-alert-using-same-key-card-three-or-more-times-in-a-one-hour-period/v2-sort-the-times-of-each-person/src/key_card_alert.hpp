#pragma once

#include <algorithm>
#include <iterator>
#include <map>
#include <string>
#include <vector>

class KeyCardAlert {
public:
    std::vector<std::string> alertNames(const std::vector<std::string>& keyName,
                                        const std::vector<std::string>& keyTime) {
        std::map<std::string, std::vector<int>> uses;  // name -> minutes; sorted by name
        for (int i = 0; i < std::ssize(keyName); ++i) {
            const std::string& t = keyTime[i];
            uses[keyName[i]].push_back(60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3)));
        }
        std::vector<std::string> out;
        for (auto& [name, times] : uses) {
            std::sort(times.begin(), times.end());
            for (int i = 2; i < std::ssize(times); ++i) {
                if (times[i] - times[i - 2] > 60) continue;
                out.push_back(name);
                break;
            }
        }
        return out;
    }
};
