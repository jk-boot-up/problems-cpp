#pragma once

#include <iterator>
#include <random>
#include <string>

#include "my_hash_map.hpp"

class TinyUrlCodec {
    inline static const std::string SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    inline static const std::string BASE = "http://tinyurl.com/";
    MyHashMap<std::string, std::string> byCode;
    std::mt19937 random{std::random_device{}()};

public:
    std::string encode(const std::string& longUrl) {
        std::string code;
        do {
            std::string b;
            for (int i = 0; i < 6; ++i) b += SYMBOLS[std::uniform_int_distribution<int>(0, 61)(random)];
            code = b;
        } while (byCode.contains(code));
        byCode[code] = longUrl;
        return BASE + code;
    }

    std::string decode(const std::string& shortUrl) { return byCode.at(shortUrl.substr(std::ssize(BASE))); }
};
