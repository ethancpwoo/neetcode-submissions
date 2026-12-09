import heapq
from collections import defaultdict

class Twitter:
    def __init__(self):
        self.user_follow = defaultdict(dict) 
        self.tweets = []
        self.order = 0
        heapq.heapify(self.tweets)     

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.tweets, (self.order, tweetId, userId))
        self.order -= 1
        self.user_follow[userId][userId] = True

    def getNewsFeed(self, userId: int) -> List[int]:
        news_feed = []
        popped_tweets = []
        i = 0

        n_tweets = len(self.tweets)
        while len(news_feed) < 10 and i < n_tweets: 
            tweet = heapq.heappop(self.tweets)
            i += 1
            popped_tweets.append(tweet)
            if self.user_follow[userId].get(tweet[2]):
                news_feed.append(tweet[1])
        
        for tweet in popped_tweets:
            heapq.heappush(self.tweets, tweet)
        return news_feed


    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_follow[followerId][followeeId] = True

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.user_follow[followerId][followeeId] = False
