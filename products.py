from __future__ import annotations
from dataclasses import dataclass
from abc import ABC, abstractmethod


@dataclass
class Product(ABC):
    id: str
    price_eur: float

    @property
    @abstractmethod
    def weight_kg(self) -> float:
       raise NotImplementedError

    def get_price(self) -> float:
        return self.price_eur


@dataclass
class Book(Product):
    title: str
    author: str
    pages: int
    weight: float 

    @property
    def weight_kg(self) -> float:
        return self.weight


@dataclass
class MusicAlbum(Product):
    artist: str
    title: str
    tracks: int
    weight: float 

    @property
    def weight_kg(self) -> float:
        return self.weight


@dataclass
class SoftwareLicense(Product):
    license_name: str

    @property
    def weight_kg(self) -> float:
       return 0.0
