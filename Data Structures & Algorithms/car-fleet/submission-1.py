class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # The idea is that sort the elements by their position and speed 
        # and fidn out how long does it take to reach the end of the stack

        cars = [(p,s) for p, s in zip(position, speed)]

        stack = []
        for p, s in sorted(cars)[::-1]:

            stack.append((target - p)/s)

            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop()
        
        return len(stack)

