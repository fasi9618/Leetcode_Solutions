class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        ans = []
        
        Kelvin = celsius + 273.15
        Fahrenheit = celsius * 1.80 + 32.00

        ans.append(Kelvin)
        ans.append(Fahrenheit)

        return ans
   
