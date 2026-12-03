"""Units for stockroom amounts.

Containers are stored in grams or millilitres. Amounts can be entered in other units (metric and US customary); they
are converted on the way in, and the unit a container was bought in is remembered so it can be shown again.
US measures are the US liquid ones (1 gal = 3.785411784 L), and ounces are avoirdupois (1 oz = 28.349523125 g).
"""
from __future__ import annotations

from typing import Optional

MASS = {"mg": 0.001, "g": 1.0, "kg": 1000.0, "oz": 28.349523125, "lb": 453.59237}
VOLUME = {"µL": 0.001, "mL": 1.0, "L": 1000.0, "fl oz": 29.5735295625, "pt": 473.176473, "qt": 946.352946,
          "gal": 3785.411784}
ALIASES = {"ul": "µL", "μl": "µL", "ml": "mL", "l": "L", "floz": "fl oz", "fl. oz": "fl oz", "pint": "pt", "quart": "qt",
           "gallon": "gal", "lbs": "lb", "ounce": "oz"}
ALL = {**MASS, **VOLUME}


def normalize(unit: Optional[str]) -> Optional[str]:
    """The canonical spelling of a unit, or None if it is not known."""
    if unit is None:
        return None
    u = unit.strip()
    if u in ALL:
        return u
    return ALIASES.get(u.lower()) or next((k for k in ALL if k.lower() == u.lower()), None)


def base(unit: str) -> str:
    """'g' for mass units, 'mL' for volume units."""
    return "g" if unit in MASS else "mL"


def to_base(value: Optional[float], unit: str) -> Optional[float]:
    return None if value is None else value * ALL[unit]


def from_base(value: Optional[float], unit: str) -> Optional[float]:
    return None if value is None else value / ALL[unit]
