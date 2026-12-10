class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 1
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        index = len(self.tweets[userId])
        self.tweets[userId].append((-self.time, userId, tweetId, index))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        h = []
        r = []
        # ok so we get the latest tweet of the followees + the user tweets. it's all a tuple and we know the index
        # the index goes down to 0 each time we drop something
        # the heap is built from the time so that's ok 
        ids_to_check = self.following[userId] | {userId}
        for uid in ids_to_check:
            if self.tweets[uid]:
                # ok the user has tweets so we pick only the latest one
                h.append(self.tweets[uid][-1])
        # cheaper this way O(n)
        heapq.heapify(h)

        # ok now we build the result
        while h and len(r) < 10:
            # pick the first one
            (_, uid, tid, index) = heapq.heappop(h)
            r.append(tid)
            # now check if there's a next one for this guy
            if index > 0:
                heapq.heappush(h, self.tweets[uid][index - 1])

        return r

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
