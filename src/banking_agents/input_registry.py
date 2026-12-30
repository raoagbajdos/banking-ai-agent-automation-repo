"""Developer-only typed input registry; never imported by portable runtime modules."""

from .inputs import INPUTS
from .market_inputs import MARKET_INPUTS

ALL_INPUTS = {**INPUTS, **MARKET_INPUTS}
