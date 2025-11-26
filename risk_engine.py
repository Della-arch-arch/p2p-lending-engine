# risk_engine.py

def calculate_interest_rate(credit_score: int, amount: float) -> float:
    """
    根据信用分和借款金额，动态计算年化利率。
    展示算法逻辑能力。
    """
    base_rate = 0.05  # 基准利率 5%

    # 信用分逻辑
    if credit_score >= 750:
        risk_premium = 0.0
    elif credit_score >= 650:
        risk_premium = 0.02
    else:
        risk_premium = 0.05  # 高风险加息

    # 金额逻辑 (借得越多，风险越高，稍微加点息)
    amount_premium = 0.0
    if amount > 50000:
        amount_premium = 0.01

    final_rate = base_rate + risk_premium + amount_premium
    return round(final_rate, 4)  # 保留4位小数