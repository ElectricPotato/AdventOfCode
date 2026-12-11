from dataclasses import dataclass
class Op:
    def do(self, acc):
        return 0

@dataclass
class OpDigit(Op):
    digit: int

    def do(self, acc):
        return acc * 10 + self.digit

@dataclass
class OpMul(Op):
    digit: int

    def do(self, acc):
        return acc * self.digit

@dataclass
class OpDiv(Op):
    digit: int

    def do(self, acc):
        return acc // self.digit

@dataclass
class OpOct(Op):
    def do(self, acc):
        return int(oct(acc)[2:])

@dataclass
class OpBackspace(Op):
    def do(self, acc):
        return acc // 10

@dataclass
class OpChange(Op):
    digitFrom: int
    digitTo: int

    def do(self, acc):
        return int(str(acc).replace(
            str(self.digitFrom), str(self.digitTo)
        ))