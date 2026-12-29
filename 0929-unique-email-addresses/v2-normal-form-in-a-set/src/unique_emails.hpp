#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"
#include "string_utils.hpp"

class UniqueEmails {
public:
    int numUniqueEmails(const std::vector<std::string>& emails) {
        MyHashSet<std::string> seen;
        for (const std::string& e : emails) {
            int at = static_cast<int>(e.find('@')), plus = static_cast<int>(e.find('+'));
            std::string local = replaceAll(e.substr(0, plus < 0 || plus > at ? at : plus), ".", "");
            seen.insert(local + e.substr(at));
        }
        return std::ssize(seen);
    }
};
