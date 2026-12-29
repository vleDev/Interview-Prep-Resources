
"""
102 ms, Beats 84% of solutions

Follow up Questions: 
1. Why is the average lookup time O(1)?
2. What circumstances would cause lookup time to become O(n)?
3. What happens if you insert 100,000 keys into your 1,000 buckets?
4. How would you resize your hash map without losing existing entries?
5. Why might someone use a linked list instead of a Python list for each bucket?
  
"""



class MyHashMap(object):

    def __init__(self):
        self.buckets = [[] for _ in range(1000)]
    
    def hash(self, key):
        return key % len(self.buckets)
        

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        index = self.hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if key == k:
                bucket[i] = (key, value)
                return

        
        bucket.append((key, value))
   
            

        

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        index = self.hash(key)
        bucket = self.buckets[index]
        for k,v in bucket:
            if key == k:
                return v

        return -1
        
        

    def remove(self, key):
        """
        :type key: int
        :rtype: None
        """

        index = self.hash(key)
        bucket=self.buckets[index]
        for i, (k,v) in enumerate(bucket): 
            if key == k: 
                bucket.remove((k,v))
        
