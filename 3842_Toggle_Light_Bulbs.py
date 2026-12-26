class Solution(object):
    def toggleLightBulbs(self, bulbs):
        state = [0] * 101

        for bulb in bulbs:
            state[bulb] ^= 1

        return [i for i in range(1, 101) if state[i]]
