"""Runtime dispatch without input-model or provider dependencies (also bundled in skills)."""

from .trading import desk_brief, desk_pnl, execution_comparison, trade_blotter
from .treasury import forecast_variance, fx_scenarios, liquidity_position, treasury_committee
from .workflows import HANDLERS

MARKET_HANDLERS = {
    "081": liquidity_position,
    "082": forecast_variance,
    "085": fx_scenarios,
    "090": treasury_committee,
    "101": desk_pnl,
    "102": trade_blotter,
    "103": execution_comparison,
    "104": desk_brief,
}
ALL_HANDLERS = {**HANDLERS, **MARKET_HANDLERS}
