#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class Twitter {
    struct Post {
        int user;
        int id;
    };

    std::vector<Post> posts;
    MyHashMap<int, MyHashSet<int>> followed;

public:
    void postTweet(int userId, int tweetId) { posts.push_back(Post{userId, tweetId}); }

    std::vector<int> getNewsFeed(int userId) {
        MyHashSet<int> people = followed.getOrDefault(userId, {});
        std::vector<int> feed;
        for (int i = std::ssize(posts) - 1; i >= 0 && std::ssize(feed) < 10; --i) {
            Post post = posts[i];
            if (post.user == userId || people.contains(post.user)) feed.push_back(post.id);
        }
        return feed;
    }

    void follow(int followerId, int followeeId) { followed[followerId].insert(followeeId); }

    void unfollow(int followerId, int followeeId) {
        if (followed.contains(followerId)) followed.at(followerId).erase(followeeId);
    }
};
