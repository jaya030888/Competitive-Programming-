class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:

        if(bills == []):
            return True
        
        if(bills[0] != 5):
            return False

        if(bills[1] == 20):
            return False

        five = 0
        ten = 0
        for i in bills:
            if(i == 5):
                five+=1
            # elif(i == 10):
            #     if(five > 0):
            #         five-=1
            #         ten+=1
            #     else:
            #         return False

            # else:
            # if(ten>0 and five >0):
            #     ten-=1
            #     five -= 1
            # elif(five>2):
            #     five-=3
            # else:
            #     return False

            elif(i == 10):
                five-=1
                ten+=1
            elif(ten>0):
                ten-=1
                five-=1
            else:
                five-=3
            
            if(five < 0):
                return False
        return True

