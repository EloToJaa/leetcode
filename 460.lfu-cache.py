# Category: algorithms
# Level: Hard
# Percent: 49.69635%



# Design and implement a data structure for a Least Frequently Used (LFU) cache.
# 
# Implement the LFUCache class:
# 
# 
# 	LFUCache(int capacity) Initializes the object with the capacity of the data structure.
# 	int get(int key) Gets the value of the key if the key exists in the cache. Otherwise, returns -1.
# 	void put(int key, int value) Update the value of the key if present, or inserts the key if not already present. When the cache reaches its capacity, it should invalidate and remove the least frequently used key before inserting a new item. For this problem, when there is a tie (i.e., two or more keys with the same frequency), the least recently used key would be invalidated.
# 
# 
# To determine the least frequently used key, a use counter is maintained for each key in the cache. The key with the smallest use counter is the least frequently used key.
# 
# When a key is first inserted into the cache, its use counter is set to 1 (due to the put operation). The use counter for a key in the cache is incremented either a get or put operation is called on it.
# 
# The functions get and put must each run in O(1) average time complexity.
# 
#  
# Example 1:
# 
# Input
# ["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"]
# [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]
# Output
# [null, null, null, 1, null, -1, 3, null, -1, 3, 4]
# 
# Explanation
# // cnt(x) = the use counter for key x
# // cache=[] will show the last used order for tiebreakers (leftmost element is  most recent)
# LFUCache lfu = new LFUCache(2);
# lfu.put(1, 1);   // cache=[1,_], cnt(1)=1
# lfu.put(2, 2);   // cache=[2,1], cnt(2)=1, cnt(1)=1
# lfu.get(1);      // return 1
#                  // cache=[1,2], cnt(2)=1, cnt(1)=2
# lfu.put(3, 3);   // 2 is the LFU key because cnt(2)=1 is the smallest, invalidate 2.
#                  // cache=[3,1], cnt(3)=1, cnt(1)=2
# lfu.get(2);      // return -1 (not found)
# lfu.get(3);      // return 3
#                  // cache=[3,1], cnt(3)=2, cnt(1)=2
# lfu.put(4, 4);   // Both 1 and 3 have the same cnt, but 1 is LRU, invalidate 1.
#                  // cache=[4,3], cnt(4)=1, cnt(3)=2
# lfu.get(1);      // return -1 (not found)
# lfu.get(3);      // return 3
#                  // cache=[3,4], cnt(4)=1, cnt(3)=3
# lfu.get(4);      // return 4
#                  // cache=[4,3], cnt(4)=2, cnt(3)=3
# 
# 
#  
# Constraints:
# 
# 
# 	1 <= capacity <= 10⁴
# 	0 <= key <= 10⁵
# 	0 <= value <= 10⁹
# 	At most 2 * 10⁵ calls will be made to get and put.
# 
# 
#  
#  
 
class ListNode:
    def __init__(self, val, prev=None, next=None) -> None:
        self.val = val
        self.prev = prev
        self.next = next

class LinkedList:
    def __init__(self):
        self.left = ListNode(0)
        self.right = ListNode(0, self.left)
        self.left.next = self.right
        self.map = {}

    def __len__(self):
        return len(self.map)

    def push_right(self, val):
        node = ListNode(val, self.right.prev, self.right)
        self.map[val] = node
        self.right.prev = node
        node.prev.next = node

    def pop(self, val):
        if val in self.map:
            node = self.map[val]
            next, prev = node.next, node.prev
            next.prev = prev
            prev.next = next
            self.map.pop(val, None)

    def pop_left(self):
        res = self.left.next.val
        self.pop(self.left.next.val)
        return res
    
    def update(self, val):
        self.pop(val)
        self.push_right(val)

from collections import defaultdict


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lfu_count = 0
        self.value_map = {}
        self.count_map = defaultdict(int)
        self.list_map = defaultdict(LinkedList)

    def counter(self, key):
        count = self.count_map[key]
        self.count_map[key] += 1
        self.list_map[count].pop(key)
        self.list_map[count + 1].push_right(key)
        
        if count == self.lfu_count and len(self.list_map[count]) == 0:
            self.lfu_count += 1

    def get(self, key: int) -> int:
        if key not in self.value_map:
            return -1
        
        self.counter(key)
        return self.value_map[key]

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key not in self.value_map and len(self.value_map) == self.capacity:
            res = self.list_map[self.lfu_count].pop_left()
            self.value_map.pop(res)
            self.count_map.pop(res)
        
        self.value_map[key] = value
        self.counter(key)
        self.lfu_count = min(self.lfu_count, self.count_map[key])


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
