from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class Smartphone:
    brand: str
    model: str
    storage_gb: int
    _battery_level: int = field(default=100, repr=False, init=False)
    installed_apps: List[str] = field(default_factory=list, repr=False)

    def __post_init__(self) -> None:
        # Ensure sensible storage and battery defaults
        if self.storage_gb <= 0:
            raise ValueError("storage_gb must be positive")
        self._battery_level = 100
        print(f"\N{MOBILE PHONE} Created: {self}")  # 📱

    @property
    def battery_level(self) -> int:
        """Battery level exposed read-only to demonstrate encapsulation.""" 
        return self._battery_level

    def _set_battery(self, value: int) -> None:
        """Encapsulated mutator that clamps the battery between 0 and 100.""" 
        self._battery_level = max(0, min(100, int(value)))

    def install_app(self, name: str) -> None:
        if name not in self.installed_apps:
            self.installed_apps.append(name)
            print(f"Installed {name}")
        else:
            print(f"{name} is already installed")

    def make_call(self, number: str, minutes: int = 1) -> None:
        print(f"Calling {number} ...")
        self.use(minutes / 30)  # ~2% per minute by default

    def use(self, hours: float) -> None:
        """Use the phone; drain roughly 15% battery per hour of use.""" 
        drain = int(round(hours * 15))
        self._set_battery(self._battery_level - drain)
        print(f"Used phone for {hours:.1f}h, battery now {self._battery_level}%")

    def charge(self, percent: int) -> None:
        self._set_battery(self._battery_level + percent)
        print(f"Charged +{percent}%, battery now {self._battery_level}%")

    def __str__(self) -> str:
        return (f"Smartphone(brand='{self.brand}', model='{self.model}', " 
                f"storage={self.storage_gb}GB, battery={self._battery_level}%)")


class GamingPhone(Smartphone):
    """A Smartphone specialization that enables a game mode and offers a benchmark.""" 

    def __init__(self, brand: str, model: str, storage_gb: int, cooling: str = "passive") -> None:
        super().__init__(brand, model, storage_gb)
        self.cooling = cooling
        self.game_mode = False

    def install_app(self, name: str) -> None:
        # Extend behavior: auto-enable game mode when a game is installed
        super().install_app(name)
        if 'game' in name.lower() or name.lower() in {'pubg', 'free fire', 'asphalt 9', 'call of duty'}:
            self.game_mode = True
            print("\N{VIDEO GAME} Game mode enabled (GamingPhone)")  # 🎮

    def run_benchmark(self) -> int:
        base = 800 + self.storage_gb // 2
        if self.cooling == 'active':
            base += 200
        if self.game_mode:
            base += 150
        print(f"Benchmark score: {base}")
        return base


if __name__ == "__main__":
    phone = GamingPhone(brand="Acme", model="Zen X", storage_gb=256, cooling="active")
    phone.install_app("YouTube")
    phone.install_app("Asphalt 9")
    phone.make_call("+254712345678", minutes=5)
    phone.use(2.0)
    phone.charge(15)
    phone.run_benchmark()
