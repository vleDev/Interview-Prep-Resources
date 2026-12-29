"""
Lessons:
"".join() 
sorted() returns a new sorted list leaving original data unchanged 
.sort() changes data in place 

You don't need to manage an index in python when you use element based iteration like my final solution below 


Attempt 1: 
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myDict = {}
        sortedArr = []
        for i in range(len(strs)):
            sortedArr.append("".join(sorted(strs[i])))  
        for i in range(len(sortedArr)):
            if sortedArr[i] not in myDict:
                myDict[sortedArr[i]] = [strs[i]]  
            
            else: 
                myDict[sortedArr[i]].append(strs[i])
            
        return list(myDict.values())
"""

#accomplished solution in 1 loop without having to initialize an array
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myDict = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in myDict: 
                myDict[key] = [word]
            else: myDict[key].append(word)

        return list(myDict.values()) 
