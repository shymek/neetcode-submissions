class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 1
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((-self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # ok so we have to build a maxheap (so reverse value)
        # it will take all of the foloweeids + the user id 
        # then just put all tweets but it has to be most recent so max heap on the tweetid
        h = []
        r = []
        for uid in self.following[userId]:
            for time, tid in self.tweets[uid]:
                heapq.heappush(h, (time, tid))
        for time, tid in self.tweets[userId]:
            heapq.heappush(h, (time, tid))

        while h and len(r) < 10:
            r.append(heapq.heappop(h)[1])
        return r

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
