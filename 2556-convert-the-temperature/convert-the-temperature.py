class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        0 <= celsius <= 1000
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32.00
        return [kelvin, fahrenheit]