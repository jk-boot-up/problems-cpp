#pragma once

#include <string>

#include "my_hash_map.hpp"

class AuthenticationManager {
    int timeToLive = 0;
    MyHashMap<std::string, int> expiry;

public:
    explicit AuthenticationManager(int timeToLive) : timeToLive(timeToLive) {}

    void generate(const std::string& tokenId, int currentTime) { expiry[tokenId] = currentTime + timeToLive; }

    void renew(const std::string& tokenId, int currentTime) {
        if (expiry.getOrDefault(tokenId, 0) > currentTime) generate(tokenId, currentTime);
    }

    int countUnexpiredTokens(int currentTime) {
        int alive = 0;
        for (int e : expiry.values())
            if (e > currentTime) ++alive;
        return alive;
    }
};
