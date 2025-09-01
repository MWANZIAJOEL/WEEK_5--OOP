from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List


class Vehicle(ABC):
    @abstractmethod
    def move(self) -> None:
        """All vehicles move, but in different ways.""" 
        raise NotImplementedError


class Car(Vehicle):
    def move(self) -> None:
        print("Driving on the road...")


class Plane(Vehicle):
    def move(self) -> None:
        print("Flying through the sky...")


class Bicycle(Vehicle):
    def move(self) -> None:
        print("Pedaling down the lane...")


class Boat(Vehicle):
    def move(self) -> None:
        print("Sailing across the water...")


if __name__ == "__main__":
    fleet: List[Vehicle] = [Car(), Plane(), Bicycle(), Boat()]
    for v in fleet:
        v.move()
