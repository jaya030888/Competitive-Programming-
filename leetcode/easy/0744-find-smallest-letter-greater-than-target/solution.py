class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        target = ord(target)
        x = letters[0]
        for i in range(len(letters)):
            letters[i] = ord(letters[i])
        
        letters = sorted(letters)
        for i in letters:
            if(i>target):
                return chr(i)
        return x

        