class measurementConversions:
    @staticmethod
    def FC(num, unit):
        if unit == "C":
            return (num - 32) * (5/9)
        if unit == "F":
            return (num * 9/5) + 32
        raise ValueError("Unsupported temperature unit")

    @staticmethod
    def MK(num, unit):
        if unit == "km":
            return num * 1.609
        if unit == "miles":
            return num / 1.609
        raise ValueError("Unsupported distance unit")

    @staticmethod
    def LG(num, unit):
        if unit == "liters":
            return num * 3.78541
        if unit == "gallons":
            return num / 3.78541
        raise ValueError("Unsupported volume unit")

    def __init__(self, num, oUnit, nUnit):
        self.num = num
        self.oUnit = oUnit
        self.nUnit = nUnit

    def __str__(self):
        if self.oUnit in {"C", "F"} and self.nUnit in {"C", "F"}:
            if self.oUnit == "F":
                return str(self.FC(self.num, "C"))
            return str(self.FC(self.num, "F"))

        if self.oUnit in {"km", "miles"} and self.nUnit in {"km", "miles"}:
            if self.oUnit == "miles":
                return str(self.MK(self.num, "km"))
            return str(self.MK(self.num, "miles"))

        if self.oUnit in {"liters", "gallons"} and self.nUnit in {"liters", "gallons"}:
            if self.oUnit == "gallons":
                return str(self.LG(self.num, "liters"))
            return str(self.LG(self.num, "gallons"))

        raise ValueError("Unsupported or mismatched units")

F32toC = measurementConversions(32, "F", "C")
print(F32toC)