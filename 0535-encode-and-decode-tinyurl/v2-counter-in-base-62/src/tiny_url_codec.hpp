#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class TinyUrlCodec {
    inline static const std::string SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    inline static const std::string BASE = "http://tinyurl.com/";
    std::vector<std::string> urls;

public:
    std::string encode(const std::string& longUrl) {
        int id = std::ssize(urls);
        urls.push_back(longUrl);
        std::string code;
        do {
            code += SYMBOLS[id % 62];
            id /= 62;
        } while (id > 0);
        std::reverse(code.begin(), code.end());
        return BASE + code;
    }

    std::string decode(const std::string& shortUrl) {
        int id = 0;
        for (int i = std::ssize(BASE); i < std::ssize(shortUrl); ++i) {
            id = id * 62 + static_cast<int>(SYMBOLS.find(shortUrl[i]));
        }
        return urls[id];
    }
};
