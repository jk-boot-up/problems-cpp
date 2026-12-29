#pragma once

#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"
#include "string_utils.hpp"

class VowelSpellchecker {
public:
    std::vector<std::string> spellchecker(const std::vector<std::string>& wordlist,
                                          const std::vector<std::string>& queries) {
        MyHashSet<std::string> exact;
        MyHashMap<std::string, std::string> lower, masked;
        for (const std::string& w : wordlist) {
            exact.insert(w);
            lower.putIfAbsent(toLowerCase(w), w);
            masked.putIfAbsent(mask(w), w);
        }
        std::vector<std::string> out;
        for (const std::string& q : queries) {
            out.push_back(exact.contains(q) ? q : lower.getOrDefault(toLowerCase(q), masked.getOrDefault(mask(q), "")));
        }
        return out;
    }

private:
    /** Lower case, with every vowel replaced by a star. */
    std::string mask(const std::string& w) {
        std::string out = toLowerCase(w);
        for (char& c : out) {
            if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') c = '*';
        }
        return out;
    }
};
