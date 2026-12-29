#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"

class SubdomainVisits {
public:
    std::vector<std::string> subdomainVisits(const std::vector<std::string>& cpdomains) {
        MyHashMap<std::string, int> visits;
        for (const std::string& entry : cpdomains) {
            int space = static_cast<int>(entry.find(' ')), count = std::stoi(entry.substr(0, space));
            for (int cut = space; cut >= 0; cut = static_cast<int>(entry.find('.', cut + 1)))
                visits[entry.substr(cut + 1)] += count;
        }
        std::vector<std::string> out;
        for (const std::string& domain : visits.keys()) out.push_back(std::to_string(visits.at(domain)) + " " + domain);
        return out;
    }
};
