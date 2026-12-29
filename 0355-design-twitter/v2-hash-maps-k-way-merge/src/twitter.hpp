#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class Twitter {
    struct Tweet {
        int id;
        int time;
    };

    MyHashMap<int, std::vector<Tweet>> tweets;
    MyHashMap<int, MyHashSet<int>> follows;
    int clock = 0;

public:
    void postTweet(int userId, int tweetId) { tweets[userId].push_back(Tweet{tweetId, clock++}); }

    std::vector<int> getNewsFeed(int userId) {
        // heap entries: {time, userId, index into that user's list}
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<int> users = {userId};
        const MyHashSet<int>* f = follows.find(userId);
        if (f != nullptr)
            for (int u : *f)
                if (u != userId) users.push_back(u);
        for (int u : users) {
            const std::vector<Tweet>* list = tweets.find(u);
            if (list != nullptr && !list->empty())
                heap.push({list->back().time, u, static_cast<int>((*list).size()) - 1});
        }
        std::vector<int> feed;
        while (std::ssize(feed) < 10 && !heap.empty()) {
            std::vector<int> top = heap.top();
            heap.pop();
            const std::vector<Tweet>& list = tweets.at(top[1]);
            feed.push_back(list[top[2]].id);
            if (top[2] > 0) heap.push({list[top[2] - 1].time, top[1], top[2] - 1});
        }
        return feed;
    }

    void follow(int followerId, int followeeId) { follows[followerId].insert(followeeId); }

    void unfollow(int followerId, int followeeId) {
        MyHashSet<int>* f = follows.find(followerId);
        if (f != nullptr) f->erase(followeeId);
    }
};
