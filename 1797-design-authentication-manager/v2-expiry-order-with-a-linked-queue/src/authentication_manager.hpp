#pragma once

#include <iterator>
#include <queue>
#include <string>
#include <utility>

#include "my_hash_map.hpp"

class AuthenticationManager {
    struct Entry {
        std::string id;
        int expiry;
    };

    int timeToLive = 0;
    MyHashMap<std::string, int> expiry;
    std::queue<Entry> queue;

public:
    explicit AuthenticationManager(int timeToLive) : timeToLive(timeToLive) {}

    void generate(const std::string& tokenId, int currentTime) {
        expiry[tokenId] = currentTime + timeToLive;
        queue.push(Entry{tokenId, currentTime + timeToLive});
    }

    void renew(const std::string& tokenId, int currentTime) {
        expire(currentTime);
        if (expiry.contains(tokenId)) generate(tokenId, currentTime);
    }

    int countUnexpiredTokens(int currentTime) {
        expire(currentTime);
        return std::ssize(expiry);
    }

private:
    void expire(int now) {
        while (!queue.empty() && queue.front().expiry <= now) {
            Entry e = std::move(queue.front());
            queue.pop();
            if (expiry.getOrDefault(e.id, 0) == e.expiry) expiry.erase(e.id);
        }
    }
};
