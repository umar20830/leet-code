
class Solution:
    def two_sum(self, num_arr, target):
        obj = {};
    
        for index, item in enumerate(num_arr):
            value = target - item;
            if value in obj:
                return [obj[value], index];
        
            obj[item] = index;


S = Solution();

# print(S.two_sum([1,2,3,4], 5));