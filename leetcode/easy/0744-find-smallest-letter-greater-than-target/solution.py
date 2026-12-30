class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        target = ord(target)
        arr = []
        for i in letters:
            arr.append(ord(i))
        
        arr = sorted(arr)
        for i in arr:
            if(i>target):
                return chr(i)
        return letters[0]

        