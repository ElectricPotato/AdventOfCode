from dataclasses import dataclass
from typing import List, Dict

class Location:
    def getLoc(self, others):
        return (0, 0)

@dataclass
class LocLit(Location): #literal
    x: int
    y: int

    def getLoc(self, others: Dict[str, Location]):
        return (self.x, self.y)

@dataclass 
class LocRel(Location): #relative
    xOffset: int
    yOffset: int
    startLoc: str

    def getLoc(self, others: Dict[str, Location]):
        x, y = others[self.startLoc].getLoc(others)
        return (x + self.xOffset, y + self.yOffset)

@dataclass
class LocBetween(Location): #between
    locA: str
    locB: str

    def getLoc(self, others: Dict[str, Location]):
        xA, yA = others[self.locA].getLoc(others)
        xB, yB = others[self.locB].getLoc(others)
        return ((xA + xB) // 2, (yA + yB) // 2)