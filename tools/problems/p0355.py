"""355. Design Twitter"""

PROBLEM = dict(
    num=355,
    slug='design-twitter',
    title='Design Twitter',
    diff='Medium',
    topic='Heap',
    spec=r"""
Design a simplified Twitter:
* `postTweet(userId, tweetId)`;
* `getNewsFeed(userId)`: the 10 most recent tweet ids posted by the user or anyone they follow, newest first;
* `follow(followerId, followeeId)` and `unfollow(followerId, followeeId)`.

**Example**
```
postTweet(1,5); getNewsFeed(1) → [5]; follow(1,2); postTweet(2,6);
getNewsFeed(1) → [6,5]; unfollow(1,2); getNewsFeed(1) → [5]
```

**Constraints**
* At most `3 * 10^4` calls.
""",
    test=r"""
TEST(example) {
    Twitter t;
    t.postTweet(1, 5);
    expectEqual({5}, t.getNewsFeed(1));
    t.follow(1, 2);
    t.postTweet(2, 6);
    expectEqual({6, 5}, t.getNewsFeed(1));
    t.unfollow(1, 2);
    expectEqual({5}, t.getNewsFeed(1));
}

TEST(onlyTenNewest) {
    Twitter t;
    for (int i = 0; i < 12; ++i) t.postTweet(1, i);
    expectEqual({11, 10, 9, 8, 7, 6, 5, 4, 3, 2}, t.getNewsFeed(1));
}
""",
    versions=[
        dict(
            name='One list of all posts',
            idea='Scan all posts from the newest until ten fit.',
            approach=r"""
**Simple storage.** All posts stand in one list in order of time. For a news feed, go backwards and take posts of the user and of followed people. If these rarely post, almost the whole list is read.

* Time: **O(T)** — for the feed with `T` posts; the other methods take O(1).
* Space: **O(T + E)** — posts and `E` follow relations.
""",
            code=r"""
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
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const P = [], F = {}; const V = h => [A.arr('posts, oldest first', P.map(p => `${p[1]} by ${p[0]}`), { hl: h }), A.map('follows', Object.fromEntries(Object.entries(F).map(([a, b]) => [a, [...b].join(', ') || 'nobody'])))]; A.step('One list for all posts.', V({})); for (const [o, a, b] of O) { if (o === 'post') { P.push([a, b]); A.step(`User ${a} posts ${b}.`, V({ [P.length - 1]: 'ok' })); } else if (o === 'follow') { (F[a] ??= new Set()).add(b); A.step(`User ${a} follows user ${b}.`, V({})); } else if (o === 'unfollow') { F[a]?.delete(b); A.step(`User ${a} no longer follows user ${b}.`, V({})); } else { const H = {}, R = []; for (let i = P.length - 1; i >= 0 && R.length < 10; i--) { const k = P[i][0] === a || F[a]?.has(P[i][0]); H[i] = k ? 'ok' : 'bad'; if (k) R.push(P[i][1]); } A.step(`Feed of user ${a}, from the newest: ${R.join(', ') || 'empty'}.`, V(H), A.arr('feed', R, { noIdx: true })); } }
}
A.scenario('Follow and unfollow', 'three users', () => run([['post', 1, 5], ['post', 3, 9], ['feed', 1], ['follow', 1, 2], ['post', 2, 6], ['feed', 1], ['unfollow', 1, 2], ['feed', 1]]));
""",
        ),
        dict(
            name='Hash maps + k-way merge',
            idea="Each user's tweets are a newest-first list; a news feed merges the lists of the user and their followees with a heap.",
            approach=r"""
**Own hash maps.** `MyHashMap<user, List<tweet>>` (tweets stored with a global timestamp) and `MyHashMap<user, MyHashSet<followee>>`.
`getNewsFeed` pushes the newest tweet of each relevant user into a max-heap by time, then pops up to 10 times, each time pushing that user's
next-older tweet.

* Time: **O(F log F)** — per feed, where F is the number of followees (posting and following are O(1)).
* Space: **O(T + E)** — all tweets and follow links.
""",
            code=r"""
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
""",
            trace=r"""
A.scenario('Two users', 'post · follow · feed · unfollow', () => {
  let clock = 0; const tw = new Map(), fol = new Map();
  const post = (u, id) => { (tw.get(u) || tw.set(u, []).get(u)).push([id, clock++]); A.step(`User ${u} posts tweet ${id} at time ${clock - 1}.`, A.hashTable('tweets by user', new Map([...tw].map(([k, v]) => [k, v.map(x => x[0]).join(',')])))); };
  const feed = u => { const users = [u, ...(fol.get(u) || [])]; const all = users.flatMap(x => (tw.get(x) || []).map(t => t)); all.sort((a, b) => b[1] - a[1]); const r = all.slice(0, 10).map(t => t[0]); A.step(`getNewsFeed(${u}): merge the newest tweets of users ${users.join(', ')} with a heap: [${r}].`, A.hashTable('follows', new Map([...fol].map(([k, v]) => [k, [...v].join(',')]))), A.text('feed', JSON.stringify(r), 'ok')); };
  post(1, 5); feed(1);
  (fol.get(1) || fol.set(1, new Set()).get(1)).add(2); A.step('User 1 follows user 2.', A.hashTable('follows', new Map([[1, '2']])));
  post(2, 6); feed(1);
  fol.get(1).delete(2); A.step('User 1 unfollows user 2.', A.hashTable('follows', new Map([[1, '']])));
  feed(1);
});
""",
        ),
    ],
)
