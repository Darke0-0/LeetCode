# Greedy

class Solution:
    def stoneGameVI(self, aliceValues: List[int], bobValues: List[int]) -> int:
        valuesSum = []
        for i in range(len(aliceValues)):
            valuesSum.append((aliceValues[i] + bobValues[i],aliceValues[i], bobValues[i]))
        
        valuesSum.sort(reverse=True)

        alicePoints = 0
        bobPoints = 0
        for i in range(len(aliceValues)):
            if i%2 == 0:
                alicePoints += valuesSum[i][1]
            else:
                bobPoints += valuesSum[i][2]

        if alicePoints > bobPoints:
            return 1
        elif alicePoints == bobPoints:
            return 0
        else:
            return -1