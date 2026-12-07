class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # days of high temp from today
        res = [0] * len(temperatures)

        stack = []


        for i, temp in enumerate(temperatures):
            # continuously pop stack if curr temp is greater than prev temp 

            while stack and temp > temperatures[stack[-1]]:
                prev_idx = stack.pop()
                res[prev_idx] = i - prev_idx
            
            stack.append(i)
        
        return res