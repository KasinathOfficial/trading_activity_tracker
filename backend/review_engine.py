# stub for post-trade review logic
def score_trade(trade: dict) -> dict:
    """Return a simple review for the closed trade.
    Example output:
    {
        'score': 72,
        'notes': 'Risked 3% of equity; stop moved after entry',
        'suggestions': ['Reduce risk to 1%', 'Avoid moving stops']
    }
    """
    # Placeholder simple heuristic
    pnl = trade.get('pnl') or 0
    score = 50
    notes = []
    suggestions = []
    if pnl > 0:
        score += 25
        notes.append('Profit achieved')
    else:
        score -= 10
        notes.append('Trade lost money')
    return {'score': score, 'notes': '; '.join(notes), 'suggestions': suggestions}
