#Brute force: keep track of all unique numbers in the array nums and have a counter for each one return the highest counters using K
#How can we use a priority Queue? We should use hashmaps to count occurences of numbers with keys being the numbers. If not in dictionary add key, count occurences when seen. Highest value keys are at the top of priority queue. Pop using K. 

import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myDict = {} 
    
        for num in nums:
            if num in myDict:
                myDict[num] +=1 # add count if it is in 
            else: 
                myDict[num] = 1 # assign 1 for new entry
        
        return heapq.nlargest(k, myDict, key=myDict.get)
