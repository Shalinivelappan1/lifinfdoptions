import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from scipy.stats import norm
from scipy.optimize import brentq
import random

st.set_page_config(page_title="Derivatives Lab — Options", page_icon="🎯", layout="wide")

def pct(x, d=2): return f"{round(x, d)}%"
def currency(x): return f"₹{x:,.2f}"

st.title("🎯 Experiential Learning Lab: Financial Derivatives — Options")
st.markdown("""
Welcome to the **Options Learning Platform**. This app covers:
- Introduction to Options
- Call & Put Option Mechanics
- Moneyness — ITM, ATM, OTM
- Payoff & Profit Diagrams
- Option Premium Components (Intrinsic + Time Value)
- Put-Call Parity
- Black-Scholes-Merton (BSM) Model
- The Greeks — Delta, Gamma, Vega, Theta, Rho
- Binomial Option Pricing
- Option Strategies — Bull/Bear Spreads, Straddle, Strangle, Butterfly
- Covered Call & Protective Put
- Collar Strategy
- Indian Options Market (NSE — Nifty, Bank Nifty)
- Implied Volatility & VIX
- Option Hedging (Delta Hedging)
- Real Options in Corporate Finance

through ✅ Interactive calculators ✅ Payoff diagrams ✅ BSM pricer ✅ Greeks dashboard ✅ Quiz engine ✅ Formula cheat sheet ✅ Case-based learning
""")

menu = st.sidebar.radio("Choose Module", [
    "Introduction to Options",
    "Call Options — Mechanics",
    "Put Options — Mechanics",
    "Moneyness — ITM ATM OTM",
    "Payoff & Profit Diagrams",
    "Option Premium Components",
    "Put-Call Parity",
    "Black-Scholes-Merton (BSM) Model",
    "The Greeks — Delta",
    "The Greeks — Gamma Vega Theta Rho",
    "Greeks Dashboard",
    "Binomial Option Pricing",
    "Bull Call Spread",
    "Bear Put Spread",
    "Straddle & Strangle",
    "Butterfly Spread",
    "Covered Call",
    "Protective Put",
    "Collar Strategy",
    "Implied Volatility & VIX",
    "Delta Hedging",
    "Indian Options Market",
    "Real Options",
    "Step-by-Step Solver",
    "AI Hint System",
    "Quiz Engine",
    "Excel Formula Trainer",
    "Formula Cheat Sheet",
    "Common Student Mistakes",
    "Advanced Quiz Bank",
    "Progress Tracker",
    "Case-Based Learning",
])

# ── BSM helper ──────────────────────────────────────────
def bsm(S, K, T, r, sigma, option_type="call"):
    if T <= 0 or sigma <= 0: return max(S-K,0) if option_type=="call" else max(K-S,0)
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    if option_type == "call":
        return S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
    else:
        return K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)

def greeks(S, K, T, r, sigma):
    if T <= 0 or sigma <= 0:
        return {"delta_call":1.0,"delta_put":-1.0,"gamma":0,"vega":0,"theta_call":0,"theta_put":0,"rho_call":0,"rho_put":0}
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    delta_c = norm.cdf(d1)
    delta_p = delta_c - 1
    gamma = norm.pdf(d1) / (S*sigma*np.sqrt(T))
    vega = S*norm.pdf(d1)*np.sqrt(T) / 100
    theta_c = (-(S*norm.pdf(d1)*sigma)/(2*np.sqrt(T)) - r*K*np.exp(-r*T)*norm.cdf(d2)) / 365
    theta_p = (-(S*norm.pdf(d1)*sigma)/(2*np.sqrt(T)) + r*K*np.exp(-r*T)*norm.cdf(-d2)) / 365
    rho_c = K*T*np.exp(-r*T)*norm.cdf(d2) / 100
    rho_p = -K*T*np.exp(-r*T)*norm.cdf(-d2) / 100
    return {"delta_call":delta_c,"delta_put":delta_p,"gamma":gamma,
            "vega":vega,"theta_call":theta_c,"theta_put":theta_p,
            "rho_call":rho_c,"rho_put":rho_p}

# =========================================================
if menu == "Introduction to Options":
    st.header("📘 Introduction to Options")
    st.markdown("""
## What is an Option?

An **option** gives the buyer the **RIGHT but NOT the OBLIGATION** to buy or sell
an underlying asset at a **specified price (strike)** on or before a **specified date (expiry)**.

The seller (writer) receives a **premium** and is **obligated** to fulfill the contract if exercised.

## Key Difference: Options vs Futures

| Feature | Options | Futures |
|---|---|---|
| **Right or Obligation?** | Right (buyer); Obligation (seller) | Obligation (both parties) |
| **Premium paid?** | Yes — buyer pays premium | No premium |
| **Maximum loss (buyer)** | Premium paid (limited) | Unlimited |
| **Maximum loss (seller)** | Unlimited | Unlimited |
| **Payoff shape** | Non-linear (asymmetric) | Linear (symmetric) |

## Types of Options

| Type | Definition |
|---|---|
| **Call Option** | Right to BUY the underlying at strike price |
| **Put Option** | Right to SELL the underlying at strike price |
| **American Option** | Can be exercised any time before expiry |
| **European Option** | Can only be exercised at expiry (NSE index options) |

## Key Terminology

| Term | Meaning |
|---|---|
| **Strike Price (K)** | Price at which option can be exercised |
| **Premium / Price** | Cost of buying the option (paid upfront) |
| **Expiry / Expiration** | Date option ceases to exist |
| **Exercise** | Activating the right to buy/sell |
| **Writer / Seller** | Counterparty who sells the option |
| **Open Interest** | Total outstanding option contracts |
""")
    st.info("**India:** NSE options are European style (exercised only at expiry). Nifty options lot = 25. Weekly + Monthly expiries available.")

# =========================================================
elif menu == "Call Options — Mechanics":
    st.header("📞 Call Options — Mechanics & Payoff")
    st.markdown("""
## Call Option

A **call option** gives the buyer the right to **BUY** the underlying at the strike price K.

| Position | Action | Pay | Receive | Max Profit | Max Loss |
|---|---|---|---|---|---|
| **Long Call** | Buy call | Premium C | Right to buy at K | Unlimited | Premium C |
| **Short Call** | Sell/write call | — | Premium C | Premium C | Unlimited |

## Payoff at Expiry

**Long Call Payoff:** max(ST − K, 0)

**Long Call Profit:** max(ST − K, 0) − C (Premium paid)

**Short Call Payoff:** −max(ST − K, 0)

**Short Call Profit:** C − max(ST − K, 0)
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        K_c = st.number_input("Strike Price K (₹)", value=22000.0)
        C = st.number_input("Call Premium C (₹)", value=250.0)
    with col2:
        show_short = st.checkbox("Show Short Call", value=True)
        show_profit = st.checkbox("Show Profit (after premium)", value=True)
    with col3:
        st.markdown(f"**BEP = K + C = ₹{K_c+C:,.0f}**")
        st.markdown(f"**Max Loss (Long) = ₹{C:,.0f}**")

    spot_range = np.arange(K_c*0.85, K_c*1.15, K_c*0.005)
    long_payoff = np.maximum(spot_range - K_c, 0)
    long_profit = long_payoff - C

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_range, y=long_payoff, mode='lines',
                             name='Long Call Payoff', line=dict(color='green', width=2)))
    if show_profit:
        fig.add_trace(go.Scatter(x=spot_range, y=long_profit, mode='lines',
                                 name='Long Call Profit', line=dict(color='blue', width=2, dash='dash')))
    if show_short:
        fig.add_trace(go.Scatter(x=spot_range, y=-long_payoff, mode='lines',
                                 name='Short Call Payoff', line=dict(color='red', width=2)))
        if show_profit:
            fig.add_trace(go.Scatter(x=spot_range, y=C-long_payoff, mode='lines',
                                     name='Short Call Profit', line=dict(color='orange', width=2, dash='dash')))
    fig.add_hline(y=0, line_color='black', line_width=1)
    fig.add_vline(x=K_c, line_dash='dash', line_color='gray', annotation_text=f'K=₹{K_c:.0f}')
    fig.add_vline(x=K_c+C, line_dash='dot', line_color='blue', annotation_text=f'BEP=₹{K_c+C:.0f}')
    fig.update_layout(title="Call Option Payoff & Profit", xaxis_title="Spot Price at Expiry ST (₹)",
                      yaxis_title="Payoff / Profit (₹)", height=400)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📊 P&L Table at Key Prices")
    key_prices = [K_c*0.9, K_c*0.95, K_c, K_c+C, K_c*1.05, K_c*1.1, K_c*1.15]
    pnl_data = []
    for sp in key_prices:
        payoff = max(sp-K_c,0)
        profit = payoff - C
        pnl_data.append({"Spot ST": round(sp,0), "Long Call Payoff": round(payoff,2),
                          "Long Call Profit": round(profit,2), "Short Call Profit": round(C-payoff,2)})
    st.dataframe(pd.DataFrame(pnl_data), use_container_width=True)

# =========================================================
elif menu == "Put Options — Mechanics":
    st.header("🔵 Put Options — Mechanics & Payoff")
    st.markdown("""
## Put Option

A **put option** gives the buyer the right to **SELL** the underlying at the strike price K.

**Long Put Payoff:** max(K − ST, 0)

**Long Put Profit:** max(K − ST, 0) − P (Premium paid)

**Break-even = K − P**
""")
    col1, col2 = st.columns(2)
    with col1:
        K_p = st.number_input("Strike Price K (₹)", value=22000.0, key="put_K")
        P = st.number_input("Put Premium P (₹)", value=200.0)
        show_short_p = st.checkbox("Show Short Put", value=True)
    with col2:
        st.metric("BEP (Long Put)", f"₹{K_p - P:,.0f}")
        st.metric("Max Profit (Long Put)", f"₹{K_p - P:,.0f} per unit")
        st.metric("Max Loss (Long Put)", f"₹{P:,.0f}")

    spot_range_p = np.arange(K_p*0.85, K_p*1.15, K_p*0.005)
    long_put_payoff = np.maximum(K_p - spot_range_p, 0)
    long_put_profit = long_put_payoff - P

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_range_p, y=long_put_payoff, mode='lines',
                             name='Long Put Payoff', line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=spot_range_p, y=long_put_profit, mode='lines',
                             name='Long Put Profit', line=dict(color='blue', width=2, dash='dash')))
    if show_short_p:
        fig.add_trace(go.Scatter(x=spot_range_p, y=-long_put_payoff, mode='lines',
                                 name='Short Put Payoff', line=dict(color='red', width=2)))
        fig.add_trace(go.Scatter(x=spot_range_p, y=P-long_put_payoff, mode='lines',
                                 name='Short Put Profit', line=dict(color='orange', width=2, dash='dash')))
    fig.add_hline(y=0, line_color='black', line_width=1)
    fig.add_vline(x=K_p, line_dash='dash', line_color='gray', annotation_text=f'K=₹{K_p:.0f}')
    fig.add_vline(x=K_p-P, line_dash='dot', line_color='blue', annotation_text=f'BEP=₹{K_p-P:.0f}')
    fig.update_layout(title="Put Option Payoff & Profit",
                      xaxis_title="Spot Price at Expiry (₹)", yaxis_title="Payoff / Profit (₹)", height=400)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Moneyness — ITM ATM OTM":
    st.header("💰 Moneyness — ITM, ATM, OTM")
    st.markdown("""
## Moneyness of an Option

| Moneyness | Call Option | Put Option |
|---|---|---|
| **In-the-Money (ITM)** | ST > K (profitable to exercise) | ST < K |
| **At-the-Money (ATM)** | ST ≈ K | ST ≈ K |
| **Out-of-the-Money (OTM)** | ST < K (not profitable) | ST > K |

## Impact on Premium

| Factor | ITM | ATM | OTM |
|---|---|---|---|
| Intrinsic Value | High | Zero | Zero |
| Time Value | Some | Highest | All premium is time value |
| Delta (call) | ~1.0 | ~0.5 | ~0.0 |
| Probability of profit | High | Medium | Low |
| Premium cost | High | Medium | Low |
""")
    col1, col2 = st.columns(2)
    with col1:
        S_money = st.number_input("Current Spot Price S (₹)", value=22000.0)
        K_money = st.number_input("Strike Price K (₹)", value=22000.0)
        opt_money = st.radio("Option Type", ["Call", "Put"])
    with col2:
        intrinsic = max(S_money-K_money,0) if opt_money=="Call" else max(K_money-S_money,0)
        if opt_money == "Call":
            if S_money > K_money: moneyness = "IN-THE-MONEY (ITM)"
            elif S_money < K_money: moneyness = "OUT-OF-THE-MONEY (OTM)"
            else: moneyness = "AT-THE-MONEY (ATM)"
        else:
            if S_money < K_money: moneyness = "IN-THE-MONEY (ITM)"
            elif S_money > K_money: moneyness = "OUT-OF-THE-MONEY (OTM)"
            else: moneyness = "AT-THE-MONEY (ATM)"

        st.metric("Moneyness", moneyness)
        st.metric("Intrinsic Value", currency(intrinsic))
        st.metric("S - K", round(S_money - K_money, 2))

    st.subheader("Moneyness Across Strike Prices")
    strikes = np.arange(S_money*0.88, S_money*1.12, S_money*0.01)
    intrinsics_c = [max(S_money-k,0) for k in strikes]
    intrinsics_p = [max(k-S_money,0) for k in strikes]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=strikes, y=intrinsics_c, mode='lines', name='Call Intrinsic', line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=strikes, y=intrinsics_p, mode='lines', name='Put Intrinsic', line=dict(color='red', width=2)))
    fig.add_vline(x=S_money, line_dash='dash', line_color='blue', annotation_text=f'Spot={S_money:.0f}')
    fig.update_layout(title="Intrinsic Value by Strike Price", xaxis_title="Strike Price K (₹)", yaxis_title="Intrinsic Value (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Payoff & Profit Diagrams":
    st.header("📊 Payoff & Profit Diagrams — All Four Positions")
    col1, col2 = st.columns(2)
    with col1:
        K_pd = st.number_input("Strike Price K (₹)", value=22000.0)
        premium_pd = st.number_input("Premium (₹)", value=300.0)
    with col2:
        spot_min = st.number_input("Min Spot on chart", value=K_pd*0.85)
        spot_max = st.number_input("Max Spot on chart", value=K_pd*1.15)

    spot_pd = np.linspace(spot_min, spot_max, 300)
    call_payoff = np.maximum(spot_pd - K_pd, 0)
    put_payoff = np.maximum(K_pd - spot_pd, 0)
    call_profit_long = call_payoff - premium_pd
    call_profit_short = premium_pd - call_payoff
    put_profit_long = put_payoff - premium_pd
    put_profit_short = premium_pd - put_payoff

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_pd, y=call_profit_long, name='Long Call', line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=spot_pd, y=call_profit_short, name='Short Call', line=dict(color='darkgreen', width=2, dash='dash')))
    fig.add_trace(go.Scatter(x=spot_pd, y=put_profit_long, name='Long Put', line=dict(color='blue', width=2)))
    fig.add_trace(go.Scatter(x=spot_pd, y=put_profit_short, name='Short Put', line=dict(color='darkblue', width=2, dash='dash')))
    fig.add_hline(y=0, line_color='black', line_width=1)
    fig.add_vline(x=K_pd, line_dash='dot', line_color='gray', annotation_text=f'K=₹{K_pd:.0f}')
    fig.update_layout(title="All Four Option Positions — Profit Diagrams",
                      xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)", height=450)
    st.plotly_chart(fig, use_container_width=True)

    st.table(pd.DataFrame({
        "Position": ["Long Call", "Short Call", "Long Put", "Short Put"],
        "BEP": [f"₹{K_pd+premium_pd:.0f}", f"₹{K_pd+premium_pd:.0f}", f"₹{K_pd-premium_pd:.0f}", f"₹{K_pd-premium_pd:.0f}"],
        "Max Profit": ["Unlimited", f"₹{premium_pd:.0f}", f"₹{K_pd-premium_pd:.0f}", f"₹{premium_pd:.0f}"],
        "Max Loss": [f"₹{premium_pd:.0f}", "Unlimited", f"₹{premium_pd:.0f}", f"₹{K_pd-premium_pd:.0f}"],
        "View": ["Bullish", "Neutral/Bearish", "Bearish", "Neutral/Bullish"],
    }))

# =========================================================
elif menu == "Option Premium Components":
    st.header("💎 Option Premium = Intrinsic Value + Time Value")
    st.markdown("""
## Decomposition of Option Premium

$$\\text{Option Premium} = \\text{Intrinsic Value} + \\text{Time Value}$$

**Intrinsic Value** = Economic value if exercised immediately
- Call: max(S − K, 0)
- Put: max(K − S, 0)

**Time Value** = Premium − Intrinsic Value (always ≥ 0)
- Reflects possibility that option moves ITM before expiry
- Highest for ATM options
- Decays to zero at expiry (Time Decay / Theta)

## Factors Affecting Option Premium

| Factor | Call Premium | Put Premium |
|---|---|---|
| Spot Price S ↑ | Increases ↑ | Decreases ↓ |
| Strike Price K ↑ | Decreases ↓ | Increases ↑ |
| Time to Expiry T ↑ | Increases ↑ | Increases ↑ |
| Volatility σ ↑ | Increases ↑ | Increases ↑ |
| Risk-free Rate r ↑ | Increases ↑ | Decreases ↓ |
| Dividend Yield d ↑ | Decreases ↓ | Increases ↑ |
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        S_prem = st.number_input("Spot Price S (₹)", value=22000.0)
        K_prem = st.number_input("Strike Price K (₹)", value=22000.0)
    with col2:
        T_prem = st.number_input("Days to Expiry", value=30.0)
        sigma_prem = st.number_input("Volatility σ (%)", value=18.0)
    with col3:
        r_prem = st.number_input("Risk-free Rate r (%)", value=7.0)

    T_yr = T_prem/365
    call_price = bsm(S_prem, K_prem, T_yr, r_prem/100, sigma_prem/100, "call")
    put_price = bsm(S_prem, K_prem, T_yr, r_prem/100, sigma_prem/100, "put")
    call_iv = max(S_prem - K_prem, 0)
    put_iv = max(K_prem - S_prem, 0)
    call_tv = call_price - call_iv
    put_tv = put_price - put_iv

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Call Option")
        c1,c2,c3 = st.columns(3)
        c1.metric("Total Premium", currency(call_price))
        c2.metric("Intrinsic Value", currency(call_iv))
        c3.metric("Time Value", currency(call_tv))
        fig_c = go.Figure(go.Bar(x=["Intrinsic","Time Value"], y=[call_iv,call_tv],
                                  marker_color=["#174EA6","#F5A623"]))
        fig_c.update_layout(title="Call Premium Breakdown", height=250, margin=dict(t=40,b=20))
        st.plotly_chart(fig_c, use_container_width=True)
    with col2:
        st.subheader("Put Option")
        c1,c2,c3 = st.columns(3)
        c1.metric("Total Premium", currency(put_price))
        c2.metric("Intrinsic Value", currency(put_iv))
        c3.metric("Time Value", currency(put_tv))
        fig_p = go.Figure(go.Bar(x=["Intrinsic","Time Value"], y=[put_iv,put_tv],
                                  marker_color=["#174EA6","#F5A623"]))
        fig_p.update_layout(title="Put Premium Breakdown", height=250, margin=dict(t=40,b=20))
        st.plotly_chart(fig_p, use_container_width=True)

# =========================================================
elif menu == "Put-Call Parity":
    st.header("⚖️ Put-Call Parity")
    st.markdown("""
## Put-Call Parity (European Options)

$$C - P = S_0 - K \\cdot e^{-rT}$$

Or equivalently:

$$C + K \\cdot e^{-rT} = P + S_0$$

**Two portfolios with identical payoffs must have identical prices** (no-arbitrage).

| Portfolio A | Portfolio B |
|---|---|
| Long Call + PV(K) in cash | Long Put + Stock |
| At expiry: max(ST-K,0)+K = max(ST,K) | At expiry: max(K-ST,0)+ST = max(ST,K) |

**If PCP violated → Arbitrage opportunity exists!**
""")
    col1, col2 = st.columns(2)
    with col1:
        S_pcp = st.number_input("Spot Price S₀ (₹)", value=22000.0)
        K_pcp = st.number_input("Strike Price K (₹)", value=22000.0)
        T_pcp = st.number_input("Days to Expiry", value=30.0)
        r_pcp = st.number_input("Risk-free Rate r (%)", value=7.0)
    with col2:
        C_pcp = st.number_input("Call Premium C (₹)", value=350.0)
        P_pcp = st.number_input("Put Premium P (₹)", value=280.0)

    T_yr_pcp = T_pcp/365
    pv_k = K_pcp * np.exp(-r_pcp/100 * T_yr_pcp)
    lhs = C_pcp - P_pcp
    rhs = S_pcp - pv_k
    deviation = lhs - rhs

    col1, col2, col3 = st.columns(3)
    col1.metric("C - P (LHS)", round(lhs, 4))
    col2.metric("S₀ - PV(K) (RHS)", round(rhs, 4))
    col3.metric("Deviation", round(deviation, 4))

    st.latex(f"C - P = {C_pcp} - {P_pcp} = {lhs:.4f}")
    st.latex(f"S_0 - Ke^{{-rT}} = {S_pcp} - {K_pcp}\\times e^{{-{r_pcp/100}\\times{T_yr_pcp:.4f}}} = {rhs:.4f}")

    if abs(deviation) < 2:
        st.success("✅ Put-Call Parity holds — no arbitrage opportunity")
    elif deviation > 2:
        st.error(f"❌ PCP violated! Call overpriced or Put underpriced. Arbitrage: Sell Call + Buy Put + Buy Stock + Borrow PV(K)")
    else:
        st.error(f"❌ PCP violated! Put overpriced or Call underpriced. Arbitrage: Buy Call + Sell Put + Short Stock + Lend PV(K)")

# =========================================================
elif menu == "Black-Scholes-Merton (BSM) Model":
    st.header("📐 Black-Scholes-Merton (BSM) Model")
    st.markdown("""
## BSM Formula

$$C = S_0 N(d_1) - K e^{-rT} N(d_2)$$

$$P = K e^{-rT} N(-d_2) - S_0 N(-d_1)$$

$$d_1 = \\frac{\\ln(S_0/K) + (r + \\sigma^2/2)T}{\\sigma\\sqrt{T}}$$

$$d_2 = d_1 - \\sigma\\sqrt{T}$$

**Assumptions:**
- Continuous trading, no transaction costs
- Log-normal distribution of returns
- Constant volatility (σ) and risk-free rate (r)
- European options only
- No dividends (basic model)
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        S = st.number_input("Spot Price S₀ (₹)", value=22000.0, key="bsm_S")
        K = st.number_input("Strike Price K (₹)", value=22000.0, key="bsm_K")
    with col2:
        T_days = st.number_input("Days to Expiry", value=30.0, key="bsm_T")
        r_bsm = st.number_input("Risk-free Rate r (%)", value=7.0, key="bsm_r")
    with col3:
        sigma_bsm = st.number_input("Volatility σ (%)", value=18.0, key="bsm_sigma")
        dividend_y = st.number_input("Dividend Yield d (%)", value=1.5, key="bsm_d")

    T_yr_bsm = T_days/365
    S_adj = S * np.exp(-dividend_y/100 * T_yr_bsm)

    call_bsm = bsm(S_adj, K, T_yr_bsm, r_bsm/100, sigma_bsm/100, "call")
    put_bsm = bsm(S_adj, K, T_yr_bsm, r_bsm/100, sigma_bsm/100, "put")

    d1 = (np.log(S_adj/K) + (r_bsm/100 + 0.5*(sigma_bsm/100)**2)*T_yr_bsm) / (sigma_bsm/100*np.sqrt(T_yr_bsm))
    d2 = d1 - sigma_bsm/100*np.sqrt(T_yr_bsm)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Call Price (BSM)", currency(call_bsm))
    col2.metric("Put Price (BSM)", currency(put_bsm))
    col3.metric("d₁", round(d1, 4))
    col4.metric("d₂", round(d2, 4))

    col1, col2 = st.columns(2)
    col1.metric("N(d₁)", round(norm.cdf(d1), 4))
    col2.metric("N(d₂)", round(norm.cdf(d2), 4))

    st.success(f"""
**BSM Step-by-step:**
- d₁ = [ln({S_adj:.0f}/{K:.0f}) + ({r_bsm/100:.4f} + {(sigma_bsm/100)**2/2:.4f}) × {T_yr_bsm:.4f}] / ({sigma_bsm/100:.4f} × √{T_yr_bsm:.4f}) = {round(d1,4)}
- d₂ = {round(d1,4)} − {sigma_bsm/100:.4f} × √{T_yr_bsm:.4f} = {round(d2,4)}
- **Call = {S_adj:.0f} × {round(norm.cdf(d1),4)} − {K:.0f}×e^(-{r_bsm/100:.4f}×{T_yr_bsm:.4f}) × {round(norm.cdf(d2),4)} = ₹{round(call_bsm,2)}**
""")

    st.subheader("📈 Option Price Sensitivity to Spot")
    spot_range_bsm = np.arange(K*0.85, K*1.15, K*0.005)
    calls_bsm = [bsm(s*np.exp(-dividend_y/100*T_yr_bsm), K, T_yr_bsm, r_bsm/100, sigma_bsm/100, "call") for s in spot_range_bsm]
    puts_bsm = [bsm(s*np.exp(-dividend_y/100*T_yr_bsm), K, T_yr_bsm, r_bsm/100, sigma_bsm/100, "put") for s in spot_range_bsm]
    intrinsic_c = [max(s-K,0) for s in spot_range_bsm]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_range_bsm, y=calls_bsm, mode='lines', name='Call (BSM)', line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=spot_range_bsm, y=puts_bsm, mode='lines', name='Put (BSM)', line=dict(color='red', width=2)))
    fig.add_trace(go.Scatter(x=spot_range_bsm, y=intrinsic_c, mode='lines', name='Call Intrinsic', line=dict(color='gray', dash='dot')))
    fig.add_vline(x=S, line_dash='dash', line_color='blue', annotation_text=f'S=₹{S:.0f}')
    fig.update_layout(title="BSM Option Prices vs Spot", xaxis_title="Spot Price (₹)", yaxis_title="Option Price (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "The Greeks — Delta":
    st.header("Δ Delta — Price Sensitivity")
    st.markdown("""
## Delta (Δ)

$$\\Delta_{call} = N(d_1) \\quad \\text{range: 0 to +1}$$

$$\\Delta_{put} = N(d_1) - 1 \\quad \\text{range: -1 to 0}$$

**Interpretation:** Change in option price for a ₹1 change in underlying price.

| Position | Delta | Meaning |
|---|---|---|
| **Long Call** | 0 to +1 | +0.5 delta: price rises ₹0.5 for every ₹1 stock rise |
| **Long Put** | -1 to 0 | -0.5 delta: price rises ₹0.5 for every ₹1 stock fall |
| **Long Stock** | +1 | Always +1 |
| **Short Stock** | -1 | Always -1 |

**ATM option delta ≈ 0.5**

**Delta as probability:** Approximately the probability of finishing ITM
""")
    col1, col2, col3 = st.columns(3)
    with col1:
        S_d = st.number_input("Spot S (₹)", value=22000.0, key="d_S")
        K_d = st.number_input("Strike K (₹)", value=22000.0, key="d_K")
    with col2:
        T_d = st.number_input("Days", value=30.0, key="d_T")
        r_d = st.number_input("r (%)", value=7.0, key="d_r")
        sigma_d = st.number_input("σ (%)", value=18.0, key="d_s")
    with col3:
        g = greeks(S_d, K_d, T_d/365, r_d/100, sigma_d/100)
        st.metric("Delta (Call)", round(g["delta_call"],4))
        st.metric("Delta (Put)", round(g["delta_put"],4))
        st.metric("Hedge ratio: short", f"{round(g['delta_call'],4)} shares per call")

    # Delta across strikes
    strikes_d = np.arange(S_d*0.85, S_d*1.15, S_d*0.01)
    deltas_c = [greeks(S_d, k, T_d/365, r_d/100, sigma_d/100)["delta_call"] for k in strikes_d]
    deltas_p = [greeks(S_d, k, T_d/365, r_d/100, sigma_d/100)["delta_put"] for k in strikes_d]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=strikes_d, y=deltas_c, mode='lines', name='Call Delta', line=dict(color='green', width=2)))
    fig.add_trace(go.Scatter(x=strikes_d, y=deltas_p, mode='lines', name='Put Delta', line=dict(color='red', width=2)))
    fig.add_hline(y=0.5, line_dash='dot', line_color='gray', annotation_text="ATM Delta ≈ 0.5")
    fig.add_vline(x=S_d, line_dash='dash', line_color='blue', annotation_text=f'Spot={S_d:.0f}')
    fig.update_layout(title="Delta vs Strike Price", xaxis_title="Strike (₹)", yaxis_title="Delta", height=380)
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "The Greeks — Gamma Vega Theta Rho":
    st.header("Γ Vega Θ ρ — The Other Greeks")
    col1, col2, col3 = st.columns(3)
    with col1:
        S_g = st.number_input("Spot S (₹)", value=22000.0, key="grk_S")
        K_g = st.number_input("Strike K (₹)", value=22000.0, key="grk_K")
    with col2:
        T_g = st.number_input("Days", value=30.0, key="grk_T")
        r_g = st.number_input("r (%)", value=7.0, key="grk_r")
    with col3:
        sigma_g = st.number_input("σ (%)", value=18.0, key="grk_s")

    g = greeks(S_g, K_g, T_g/365, r_g/100, sigma_g/100)
    call_p = bsm(S_g, K_g, T_g/365, r_g/100, sigma_g/100, "call")
    put_p = bsm(S_g, K_g, T_g/365, r_g/100, sigma_g/100, "put")

    st.subheader("Greeks Summary")
    greeks_df = pd.DataFrame({
        "Greek": ["Gamma (Γ)", "Vega (ν)", "Theta (Θ) — Call", "Theta (Θ) — Put", "Rho (ρ) — Call", "Rho (ρ) — Put"],
        "Value": [round(g["gamma"],6), round(g["vega"],4), round(g["theta_call"],4),
                  round(g["theta_put"],4), round(g["rho_call"],4), round(g["rho_put"],4)],
        "Meaning": [
            f"Delta changes by {round(g['gamma'],6)} for each ₹1 spot move",
            f"Option price changes by {round(g['vega'],4)} for 1% vol change",
            f"Call loses ₹{abs(round(g['theta_call'],4))} per day (time decay)",
            f"Put loses ₹{abs(round(g['theta_put'],4))} per day (time decay)",
            f"Call gains ₹{round(g['rho_call'],4)} for 1% rate rise",
            f"Put loses ₹{abs(round(g['rho_put'],4))} for 1% rate rise",
        ]
    })
    st.table(greeks_df)

    st.subheader("Greek Profiles")
    tab1, tab2, tab3 = st.tabs(["Gamma vs Spot", "Theta Decay over Time", "Vega vs Volatility"])
    with tab1:
        spots = np.arange(S_g*0.85, S_g*1.15, S_g*0.01)
        gammas = [greeks(s, K_g, T_g/365, r_g/100, sigma_g/100)["gamma"] for s in spots]
        fig = go.Figure(go.Scatter(x=spots, y=gammas, mode='lines', line=dict(color='purple', width=2)))
        fig.add_vline(x=S_g, line_dash='dash', line_color='blue')
        fig.update_layout(title="Gamma vs Spot Price (peaks at ATM)", xaxis_title="Spot", yaxis_title="Gamma")
        st.plotly_chart(fig, use_container_width=True)
    with tab2:
        days_left = np.arange(1, 91, 1)
        thetas = [greeks(S_g, K_g, d/365, r_g/100, sigma_g/100)["theta_call"] for d in days_left]
        fig = go.Figure(go.Scatter(x=days_left, y=thetas, mode='lines', line=dict(color='orange', width=2)))
        fig.update_layout(title="Theta (Time Decay) — accelerates near expiry",
                          xaxis_title="Days to Expiry", yaxis_title="Theta (₹/day)",
                          xaxis=dict(autorange="reversed"))
        st.plotly_chart(fig, use_container_width=True)
    with tab3:
        vols = np.arange(0.05, 0.60, 0.01)
        vegas = [greeks(S_g, K_g, T_g/365, r_g/100, v)["vega"] for v in vols]
        fig = go.Figure(go.Scatter(x=vols*100, y=vegas, mode='lines', line=dict(color='teal', width=2)))
        fig.update_layout(title="Vega vs Volatility", xaxis_title="Volatility (%)", yaxis_title="Vega")
        st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Greeks Dashboard":
    st.header("📊 Greeks Dashboard — Real-time Option Analysis")
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1: S_dash = st.number_input("Spot S", value=22000.0, key="dash_S")
    with col2: K_dash = st.number_input("Strike K", value=22000.0, key="dash_K")
    with col3: T_dash = st.number_input("Days", value=30.0, key="dash_T")
    with col4: r_dash = st.number_input("r%", value=7.0, key="dash_r")
    with col5: sigma_dash = st.number_input("σ%", value=18.0, key="dash_s")

    g_dash = greeks(S_dash, K_dash, T_dash/365, r_dash/100, sigma_dash/100)
    call_dash = bsm(S_dash, K_dash, T_dash/365, r_dash/100, sigma_dash/100, "call")
    put_dash = bsm(S_dash, K_dash, T_dash/365, r_dash/100, sigma_dash/100, "put")

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Call Price", currency(call_dash))
    c2.metric("Put Price", currency(put_dash))
    c3.metric("Δ Call", round(g_dash["delta_call"],4))
    c4.metric("Δ Put", round(g_dash["delta_put"],4))
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Γ (Gamma)", round(g_dash["gamma"],6))
    c2.metric("ν (Vega) per 1%σ", round(g_dash["vega"],4))
    c3.metric("Θ Call (per day)", round(g_dash["theta_call"],4))
    c4.metric("ρ Call (per 1%r)", round(g_dash["rho_call"],4))

# =========================================================
elif menu == "Binomial Option Pricing":
    st.header("🌳 Binomial Option Pricing Model")
    st.markdown("""
## One-Step Binomial Model

$$\\text{Option Value} = e^{-rT} \\times [p \\times f_u + (1-p) \\times f_d]$$

$$p = \\frac{e^{rT} - d}{u - d} \\quad \\text{(risk-neutral probability)}$$

Where: **u** = up factor, **d** = down factor
""")
    col1, col2 = st.columns(2)
    with col1:
        S_bin = st.number_input("Spot Price S₀ (₹)", value=100.0)
        K_bin = st.number_input("Strike Price K (₹)", value=105.0)
        T_bin = st.number_input("Time Period T (years)", value=0.5)
        r_bin = st.number_input("Risk-free Rate r (%)", value=7.0)
    with col2:
        u_bin = st.number_input("Up factor u", value=1.15)
        d_bin = st.number_input("Down factor d", value=0.90)
        opt_bin = st.radio("Option Type", ["Call", "Put"], key="bin_opt")
        steps = st.radio("Steps", ["1-Step", "2-Step"])

    Su = S_bin * u_bin; Sd = S_bin * d_bin
    erT = np.exp(r_bin/100 * T_bin)
    p = (erT - d_bin) / (u_bin - d_bin)

    if steps == "1-Step":
        fu = max(Su-K_bin,0) if opt_bin=="Call" else max(K_bin-Su,0)
        fd = max(Sd-K_bin,0) if opt_bin=="Call" else max(K_bin-Sd,0)
        f0 = np.exp(-r_bin/100*T_bin) * (p*fu + (1-p)*fd)

        st.subheader("One-Step Tree")
        st.markdown(f"""
```
                    Su = ₹{Su:.2f}  →  f_u = ₹{fu:.2f}
S₀ = ₹{S_bin:.2f}  →  f = ₹{round(f0,4):.4f}
                    Sd = ₹{Sd:.2f}  →  f_d = ₹{fd:.2f}
```
**Risk-neutral probability p = ({erT:.4f} - {d_bin}) / ({u_bin} - {d_bin}) = {round(p,4)}**
""")
        st.success(f"Option Value = e^(-{r_bin/100}×{T_bin}) × [{round(p,4)}×{fu} + {round(1-p,4)}×{fd}] = **₹{round(f0,4)}**")
    else:
        Suu = S_bin*u_bin**2; Sud = S_bin*u_bin*d_bin; Sdd = S_bin*d_bin**2
        T_step = T_bin/2
        erT2 = np.exp(r_bin/100*T_step); p2=(erT2-d_bin)/(u_bin-d_bin)
        fuu = max(Suu-K_bin,0) if opt_bin=="Call" else max(K_bin-Suu,0)
        fud = max(Sud-K_bin,0) if opt_bin=="Call" else max(K_bin-Sud,0)
        fdd = max(Sdd-K_bin,0) if opt_bin=="Call" else max(K_bin-Sdd,0)
        fu2 = np.exp(-r_bin/100*T_step)*(p2*fuu+(1-p2)*fud)
        fd2 = np.exp(-r_bin/100*T_step)*(p2*fud+(1-p2)*fdd)
        f0_2 = np.exp(-r_bin/100*T_step)*(p2*fu2+(1-p2)*fd2)
        st.success(f"2-Step Option Value = **₹{round(f0_2,4)}**")
        col1,col2,col3 = st.columns(3)
        col1.metric("f_uu",round(fuu,2)); col1.metric("f_ud",round(fud,2)); col1.metric("f_dd",round(fdd,2))
        col2.metric("f_u",round(fu2,4)); col2.metric("f_d",round(fd2,4))
        col3.metric("f₀",round(f0_2,4))

    bsm_compare = bsm(S_bin, K_bin, T_bin, r_bin/100, 0.20, opt_bin.lower())
    st.info(f"BSM price (σ=20% for comparison) = ₹{round(bsm_compare,4)}")

# =========================================================
elif menu == "Bull Call Spread":
    st.header("📈 Bull Call Spread")
    st.markdown("""
## Bull Call Spread

**View:** Moderately bullish — expect moderate rise, not explosive

**Construction:** Buy lower strike call (K₁) + Sell higher strike call (K₂)

**Cost:** Net debit = C₁ − C₂ (buy expensive, sell cheaper)

| Metric | Formula |
|---|---|
| Max Profit | (K₂ − K₁) − Net Premium |
| Max Loss | Net Premium paid (C₁ − C₂) |
| BEP | K₁ + Net Premium |
""")
    col1, col2 = st.columns(2)
    with col1:
        K1_bcs = st.number_input("Lower Strike K₁ (₹)", value=21800.0)
        C1_bcs = st.number_input("Call Premium at K₁ (₹)", value=450.0)
    with col2:
        K2_bcs = st.number_input("Higher Strike K₂ (₹)", value=22200.0)
        C2_bcs = st.number_input("Call Premium at K₂ (₹)", value=200.0)

    net_premium = C1_bcs - C2_bcs
    max_profit = (K2_bcs - K1_bcs) - net_premium
    bep_bcs = K1_bcs + net_premium

    col1,col2,col3 = st.columns(3)
    col1.metric("Net Debit (Max Loss)", currency(net_premium))
    col2.metric("Max Profit", currency(max_profit))
    col3.metric("Break-even", currency(bep_bcs))

    spot_bcs = np.linspace(K1_bcs*0.9, K2_bcs*1.1, 300)
    long_call_1 = np.maximum(spot_bcs - K1_bcs, 0) - C1_bcs
    short_call_2 = C2_bcs - np.maximum(spot_bcs - K2_bcs, 0)
    spread_profit = long_call_1 + short_call_2

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_bcs, y=spread_profit, mode='lines', name='Bull Call Spread', line=dict(color='blue', width=3)))
    fig.add_hline(y=0, line_color='black')
    fig.add_vline(x=K1_bcs, line_dash='dot', annotation_text=f'K₁={K1_bcs:.0f}')
    fig.add_vline(x=K2_bcs, line_dash='dot', annotation_text=f'K₂={K2_bcs:.0f}')
    fig.add_vline(x=bep_bcs, line_dash='dash', line_color='green', annotation_text=f'BEP={bep_bcs:.0f}')
    fig.update_layout(title="Bull Call Spread Profit/Loss", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Bear Put Spread":
    st.header("📉 Bear Put Spread")
    st.markdown("""
## Bear Put Spread

**View:** Moderately bearish

**Construction:** Buy higher strike put (K₁) + Sell lower strike put (K₂)

| Metric | Formula |
|---|---|
| Max Profit | (K₁ − K₂) − Net Premium |
| Max Loss | Net Premium paid |
| BEP | K₁ − Net Premium |
""")
    col1, col2 = st.columns(2)
    with col1:
        K1_bps = st.number_input("Higher Strike K₁ (₹)", value=22200.0)
        P1_bps = st.number_input("Put Premium at K₁ (₹)", value=400.0)
    with col2:
        K2_bps = st.number_input("Lower Strike K₂ (₹)", value=21800.0)
        P2_bps = st.number_input("Put Premium at K₂ (₹)", value=180.0)

    net_p = P1_bps - P2_bps
    max_pr = (K1_bps - K2_bps) - net_p
    bep_bps = K1_bps - net_p

    col1,col2,col3 = st.columns(3)
    col1.metric("Net Debit (Max Loss)", currency(net_p))
    col2.metric("Max Profit", currency(max_pr))
    col3.metric("Break-even", currency(bep_bps))

    spot_bps = np.linspace(K2_bps*0.9, K1_bps*1.1, 300)
    long_put_1 = np.maximum(K1_bps - spot_bps, 0) - P1_bps
    short_put_2 = P2_bps - np.maximum(K2_bps - spot_bps, 0)
    spread_profit_bps = long_put_1 + short_put_2

    fig = go.Figure(go.Scatter(x=spot_bps, y=spread_profit_bps, mode='lines', name='Bear Put Spread', line=dict(color='red', width=3)))
    fig.add_hline(y=0, line_color='black')
    fig.add_vline(x=bep_bps, line_dash='dash', line_color='green', annotation_text=f'BEP={bep_bps:.0f}')
    fig.update_layout(title="Bear Put Spread P&L", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Straddle & Strangle":
    st.header("🔱 Straddle & Strangle")
    st.markdown("""
## Straddle

**View:** Expect big move but direction unknown (earnings, budget, election)

**Construction:** Buy ATM Call + Buy ATM Put (same strike K)

**BEP:** K − (C+P) or K + (C+P)    |    **Max Loss:** C + P (if price stays at K)

## Strangle

**Construction:** Buy OTM Call (K₂) + Buy OTM Put (K₁) where K₁ < K₂

**Cheaper than straddle** but needs bigger move to profit
""")
    strategy = st.radio("Strategy", ["Straddle", "Strangle"])
    col1, col2 = st.columns(2)
    with col1:
        S_ss = st.number_input("Spot Price (₹)", value=22000.0)
        if strategy == "Straddle":
            K_ss = st.number_input("Strike K (₹)", value=22000.0)
            C_ss = st.number_input("Call Premium (₹)", value=350.0)
            P_ss = st.number_input("Put Premium (₹)", value=320.0)
            net_cost = C_ss + P_ss
            bep_up = K_ss + net_cost; bep_dn = K_ss - net_cost
        else:
            K1_str = st.number_input("Put Strike K₁ (₹)", value=21700.0)
            K2_str = st.number_input("Call Strike K₂ (₹)", value=22300.0)
            C_str = st.number_input("Call Premium (₹)", value=180.0)
            P_str = st.number_input("Put Premium (₹)", value=160.0)
            net_cost = C_str + P_str
            bep_up = K2_str + net_cost; bep_dn = K1_str - net_cost
    with col2:
        st.metric("Net Cost (Max Loss)", currency(net_cost))
        st.metric("Upper BEP", currency(bep_up))
        st.metric("Lower BEP", currency(bep_dn))
        st.metric("Break-even Range", f"₹{round(bep_up-bep_dn,0):.0f}")

    spot_ss = np.linspace(S_ss*0.85, S_ss*1.15, 300)
    if strategy == "Straddle":
        profits = np.maximum(spot_ss-K_ss,0) + np.maximum(K_ss-spot_ss,0) - net_cost
    else:
        profits = np.maximum(spot_ss-K2_str,0) + np.maximum(K1_str-spot_ss,0) - net_cost

    fig = go.Figure(go.Scatter(x=spot_ss, y=profits, mode='lines',
                               name=strategy, line=dict(color='purple', width=3)))
    fig.add_hline(y=0, line_color='black')
    fig.add_hline(y=-net_cost, line_dash='dot', line_color='red', annotation_text=f'Max Loss = ₹{net_cost:.0f}')
    fig.update_layout(title=f"{strategy} Profit Diagram", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)
    st.info("Use straddle/strangle before earnings announcements, budget, RBI policy — when big move expected but direction uncertain.")

# =========================================================
elif menu == "Butterfly Spread":
    st.header("🦋 Butterfly Spread")
    st.markdown("""
## Long Butterfly Spread (Calls)

**View:** Low volatility — expect price to stay near K₂

**Construction:** Buy 1 K₁ Call + Sell 2 K₂ Calls + Buy 1 K₃ Call

(K₁ < K₂ < K₃, usually equidistant)

| Metric | Value |
|---|---|
| Max Profit | K₂ − K₁ − Net Premium |
| Max Loss | Net Premium paid |
| BEPs | K₁ + Net Premium and K₃ − Net Premium |
""")
    col1, col2 = st.columns(2)
    with col1:
        K1_bf = st.number_input("K₁ (Lower Strike)", value=21700.0)
        K2_bf = st.number_input("K₂ (Middle Strike)", value=22000.0)
        K3_bf = st.number_input("K₃ (Upper Strike)", value=22300.0)
    with col2:
        C1_bf = st.number_input("Call Premium K₁", value=550.0)
        C2_bf = st.number_input("Call Premium K₂", value=300.0)
        C3_bf = st.number_input("Call Premium K₃", value=120.0)

    net_cost_bf = C1_bf - 2*C2_bf + C3_bf
    max_profit_bf = (K2_bf - K1_bf) - net_cost_bf
    bep1_bf = K1_bf + net_cost_bf; bep2_bf = K3_bf - net_cost_bf

    col1,col2,col3 = st.columns(3)
    col1.metric("Net Cost", currency(net_cost_bf))
    col2.metric("Max Profit", currency(max_profit_bf))
    col3.metric("Max Loss", currency(net_cost_bf))

    spot_bf = np.linspace(K1_bf*0.95, K3_bf*1.05, 300)
    long_k1 = np.maximum(spot_bf-K1_bf,0) - C1_bf
    short_2k2 = 2*(C2_bf - np.maximum(spot_bf-K2_bf,0))
    long_k3 = np.maximum(spot_bf-K3_bf,0) - C3_bf
    butterfly_pnl = long_k1 + short_2k2 + long_k3

    fig = go.Figure(go.Scatter(x=spot_bf, y=butterfly_pnl, mode='lines',
                               name='Butterfly', line=dict(color='teal', width=3)))
    fig.add_hline(y=0, line_color='black')
    for k, label in [(K1_bf,'K₁'),(K2_bf,'K₂'),(K3_bf,'K₃')]:
        fig.add_vline(x=k, line_dash='dot', annotation_text=label)
    fig.update_layout(title="Butterfly Spread P&L", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Covered Call":
    st.header("📞 Covered Call Strategy")
    st.markdown("""
## Covered Call

**Position:** Long Stock + Short (Sell) Call

**View:** Neutral to mildly bullish — generate income from stock held

**Income:** Call premium received

| Metric | Formula |
|---|---|
| Max Profit | (K − S₀) + C (premium received) |
| Max Loss | S₀ − C (stock falls to zero) |
| BEP | S₀ − C |
""")
    col1, col2 = st.columns(2)
    with col1:
        S0_cc = st.number_input("Stock Purchase Price S₀ (₹)", value=22000.0)
        K_cc = st.number_input("Call Strike K (₹)", value=22300.0)
        C_cc = st.number_input("Call Premium Received C (₹)", value=250.0)
    with col2:
        bep_cc = S0_cc - C_cc
        max_profit_cc = (K_cc - S0_cc) + C_cc
        st.metric("BEP", currency(bep_cc))
        st.metric("Max Profit", currency(max_profit_cc))
        st.metric("Max Loss (theoretical)", currency(S0_cc - C_cc))

    spot_cc = np.linspace(S0_cc*0.85, K_cc*1.1, 300)
    stock_pnl = spot_cc - S0_cc
    short_call_pnl = C_cc - np.maximum(spot_cc - K_cc, 0)
    covered_call_pnl = stock_pnl + short_call_pnl

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_cc, y=covered_call_pnl, mode='lines', name='Covered Call', line=dict(color='blue', width=3)))
    fig.add_trace(go.Scatter(x=spot_cc, y=stock_pnl, mode='lines', name='Stock Only', line=dict(color='gray', dash='dot')))
    fig.add_hline(y=0, line_color='black')
    fig.add_vline(x=K_cc, line_dash='dot', annotation_text=f'Cap at K={K_cc:.0f}')
    fig.update_layout(title="Covered Call P&L", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)
    st.info("Covered call = income strategy. Premium enhances return if stock stays below K. Upside capped at K. Used by long-term investors to earn extra income.")

# =========================================================
elif menu == "Protective Put":
    st.header("🛡️ Protective Put Strategy")
    st.markdown("""
## Protective Put (Portfolio Insurance)

**Position:** Long Stock + Long Put

**View:** Long stock but want downside protection

**Effect:** Limits downside to Strike K; full upside retained

| Metric | Formula |
|---|---|
| Max Loss | S₀ − K + P (limited) |
| Max Profit | Unlimited (stock upside − premium) |
| BEP | S₀ + P |
""")
    col1, col2 = st.columns(2)
    with col1:
        S0_pp = st.number_input("Stock Purchase Price S₀ (₹)", value=22000.0)
        K_pp = st.number_input("Put Strike K (₹)", value=21700.0)
        P_pp = st.number_input("Put Premium Paid (₹)", value=200.0)
    with col2:
        max_loss_pp = S0_pp - K_pp + P_pp
        bep_pp = S0_pp + P_pp
        st.metric("Max Loss (limited)", currency(max_loss_pp))
        st.metric("BEP", currency(bep_pp))
        st.metric("Protection floor", currency(K_pp))

    spot_pp = np.linspace(K_pp*0.9, S0_pp*1.15, 300)
    stock_pnl_pp = spot_pp - S0_pp
    long_put_pnl = np.maximum(K_pp - spot_pp, 0) - P_pp
    protective_put_pnl = stock_pnl_pp + long_put_pnl

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_pp, y=protective_put_pnl, mode='lines', name='Protective Put', line=dict(color='green', width=3)))
    fig.add_trace(go.Scatter(x=spot_pp, y=stock_pnl_pp, mode='lines', name='Stock Only', line=dict(color='gray', dash='dot')))
    fig.add_hline(y=0, line_color='black')
    fig.add_hline(y=-max_loss_pp, line_dash='dot', line_color='red', annotation_text=f'Max Loss=₹{max_loss_pp:.0f}')
    fig.update_layout(title="Protective Put P&L", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Collar Strategy":
    st.header("🔗 Collar Strategy")
    st.markdown("""
## Collar = Protective Put + Covered Call

**Position:** Long Stock + Long Put (K₁) + Short Call (K₂)

**Effect:** Caps both upside (at K₂) and downside (at K₁)

**Cost:** Near zero (put cost offset by call premium received) = "Zero-cost collar"

Used by: Promoters hedging large stock positions, PE investors, long-term holders
""")
    col1, col2 = st.columns(2)
    with col1:
        S0_col = st.number_input("Stock Price S₀ (₹)", value=22000.0)
        K1_col = st.number_input("Put Strike K₁ (₹)", value=21500.0)
        P_col = st.number_input("Put Premium Paid (₹)", value=220.0)
    with col2:
        K2_col = st.number_input("Call Strike K₂ (₹)", value=22500.0)
        C_col = st.number_input("Call Premium Received (₹)", value=200.0)
        net_cost_col = P_col - C_col
        st.metric("Net Cost of Collar", currency(net_cost_col))
        st.metric("Protected Range", f"₹{K1_col:.0f} to ₹{K2_col:.0f}")

    spot_col = np.linspace(K1_col*0.9, K2_col*1.1, 300)
    stock_p = spot_col - S0_col
    long_p = np.maximum(K1_col - spot_col, 0) - P_col
    short_c = C_col - np.maximum(spot_col - K2_col, 0)
    collar_pnl = stock_p + long_p + short_c

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_col, y=collar_pnl, mode='lines', name='Collar', line=dict(color='purple', width=3)))
    fig.add_trace(go.Scatter(x=spot_col, y=stock_p, mode='lines', name='Stock Only', line=dict(color='gray', dash='dot')))
    fig.add_hline(y=0, line_color='black')
    fig.update_layout(title="Collar Strategy P&L", xaxis_title="Spot at Expiry (₹)", yaxis_title="Profit (₹)")
    st.plotly_chart(fig, use_container_width=True)

# =========================================================
elif menu == "Implied Volatility & VIX":
    st.header("📊 Implied Volatility & VIX")
    st.markdown("""
## Implied Volatility (IV)

**Implied Volatility** is the volatility the market "implies" through the option price.
It is the σ that makes BSM price = market price.

**IV is forward-looking** (unlike historical volatility which is backward-looking)

## India VIX

**India VIX** = NSE's Fear Index — implied volatility of Nifty over next 30 days

| VIX Level | Market Condition |
|---|---|
| < 12 | Very low volatility — complacency |
| 12–18 | Normal market conditions |
| 18–25 | Elevated uncertainty |
| 25–40 | High fear — good time to sell options (premium-rich) |
| > 40 | Extreme panic (seen in March 2020 COVID crash) |

## Volatility Smile / Skew

In practice, IV is not constant across strikes — options away from ATM have higher IV.
**Put skew:** OTM puts have higher IV than OTM calls (demand for downside protection)
""")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Implied Volatility Calculator")
        S_iv = st.number_input("Spot S (₹)", value=22000.0)
        K_iv = st.number_input("Strike K (₹)", value=22000.0)
        T_iv = st.number_input("Days to Expiry", value=30.0)
        r_iv = st.number_input("Risk-free Rate r (%)", value=7.0)
        market_price = st.number_input("Observed Market Price (₹)", value=350.0)
        opt_iv = st.radio("Option Type", ["call", "put"], key="iv_type")

    with col2:
        try:
            iv_found = brentq(
                lambda sigma: bsm(S_iv, K_iv, T_iv/365, r_iv/100, sigma, opt_iv) - market_price,
                0.001, 10.0
            ) * 100
            st.metric("Implied Volatility", pct(iv_found))
            st.success(f"Market is pricing in σ = {round(iv_found,2)}% annual volatility")
        except:
            st.error("Cannot find IV — check inputs (price may be outside BSM bounds)")

    st.subheader("Volatility Skew across Strikes")
    iv_skew_data = pd.DataFrame({
        "Strike": [21000, 21500, 22000, 22500, 23000],
        "IV% (Typical)": [22.5, 20.5, 18.0, 18.5, 19.5],
        "Moneyness": ["Deep OTM Put","OTM Put","ATM","OTM Call","Deep OTM Call"]
    })
    st.table(iv_skew_data)
    fig_sk = go.Figure(go.Scatter(x=[21000,21500,22000,22500,23000],
                                   y=[22.5,20.5,18.0,18.5,19.5],
                                   mode='lines+markers', line=dict(color='purple', width=2)))
    fig_sk.update_layout(title="Volatility Skew (Smile) — Nifty Options (Typical)",
                          xaxis_title="Strike Price (₹)", yaxis_title="Implied Volatility (%)")
    st.plotly_chart(fig_sk, use_container_width=True)

# =========================================================
elif menu == "Delta Hedging":
    st.header("Δ Delta Hedging")
    st.markdown("""
## Delta Hedging — Making the Portfolio Delta-Neutral

A **delta-neutral** portfolio has zero net delta — unaffected by small price moves.

**For a Short Call position:**

$$N_{shares} = \\Delta_{call} \\times \\text{Number of options sold}$$

**Rebalancing required** as delta changes with spot price (gamma effect).

**Example:**
- Sold 100 call options (each on 1 share), Δ = 0.6
- Must BUY 60 shares to be delta-neutral
- If spot rises: delta rises → must buy more shares
- This is called **dynamic rebalancing**
""")
    col1, col2 = st.columns(2)
    with col1:
        S_dh = st.number_input("Current Spot (₹)", value=22000.0)
        K_dh = st.number_input("Strike K (₹)", value=22000.0)
        T_dh = st.number_input("Days to Expiry", value=30.0)
        r_dh = st.number_input("r (%)", value=7.0)
        sigma_dh = st.number_input("σ (%)", value=18.0)
        n_options = st.number_input("Options Sold (contracts × lot)", value=2500.0)
    with col2:
        g_dh = greeks(S_dh, K_dh, T_dh/365, r_dh/100, sigma_dh/100)
        delta_c = g_dh["delta_call"]
        shares_to_buy = delta_c * n_options
        call_price_dh = bsm(S_dh, K_dh, T_dh/365, r_dh/100, sigma_dh/100, "call")

        st.metric("Call Delta", round(delta_c, 4))
        st.metric("Shares to Buy (hedge)", round(shares_to_buy, 0))
        st.metric("Call Price", currency(call_price_dh))
        st.metric("Portfolio Delta", "≈ 0 (delta-neutral)")

    st.subheader("Delta Rebalancing Table")
    spot_scenarios_dh = [S_dh*0.95, S_dh*0.98, S_dh, S_dh*1.02, S_dh*1.05]
    dh_data = []
    for s in spot_scenarios_dh:
        g_s = greeks(s, K_dh, T_dh/365, r_dh/100, sigma_dh/100)
        d_s = g_s["delta_call"]
        shares_s = d_s * n_options
        dh_data.append({"Spot": round(s,0), "Delta": round(d_s,4),
                        "Shares Needed": round(shares_s,0),
                        "Change from Current": round(shares_s - shares_to_buy, 0)})
    st.dataframe(pd.DataFrame(dh_data), use_container_width=True)
    st.info("As spot rises, call delta rises → must BUY more shares. As spot falls, delta falls → must SELL shares. This is costly (buy high, sell low) — the gamma cost of hedging.")

# =========================================================
elif menu == "Indian Options Market":
    st.header("🇮🇳 Indian Options Market (NSE)")
    st.markdown("""
## NSE Options — Key Contracts

| Contract | Lot Size | Weekly? | Style | Settlement |
|---|---|---|---|---|
| Nifty 50 Options | 25 | Yes (Thurs) | European | Cash |
| Bank Nifty Options | 15 | Yes (Wed) | European | Cash |
| Fin Nifty Options | 40 | Yes (Tue) | European | Cash |
| Individual Stock Options | Varies | No (monthly) | American | Cash |
| Sensex Options (BSE) | 10 | Yes | European | Cash |

## India Options Market Facts (2024)

- NSE options turnover: **₹500–1000 lakh crore/day** notional (world's largest)
- Most active: **Weekly Nifty 50 options** (especially 0-DTE near expiry)
- India VIX range: 10–40 (long-term average ~16)
- Margin: SPAN + Exposure (upfront from Aug 2021 SEBI reform)
- 70%+ of options expire worthless (OTM buyers mostly lose)

## SEBI Key Rules

- **Position limits:** FIIs/clients have exposure limits
- **Weekly options:** Available for index (not stocks)
- **STT:** Securities Transaction Tax on options (sell side)
- **No naked short selling** for retail in stocks
""")
    st.subheader("Nifty Option Chain (Sample)")
    nifty_spot = 22000
    strikes = [21500, 21700, 21800, 21900, 22000, 22100, 22200, 22300, 22500]
    sample_chain = []
    for k in strikes:
        c = bsm(nifty_spot, k, 7/365, 0.07, 0.18, "call")
        p = bsm(nifty_spot, k, 7/365, 0.07, 0.18, "put")
        g = greeks(nifty_spot, k, 7/365, 0.07, 0.18)
        moneyness = "ATM" if k==nifty_spot else ("ITM-C" if k<nifty_spot else "OTM-C")
        sample_chain.append({
            "Strike": k, "Call": round(c,1), "Put": round(p,1),
            "Call Δ": round(g["delta_call"],3), "Put Δ": round(g["delta_put"],3),
            "Gamma": round(g["gamma"],5), "Status": moneyness
        })
    st.dataframe(pd.DataFrame(sample_chain), use_container_width=True)
    st.caption(f"Sample chain: Nifty Spot={nifty_spot}, 7 days to expiry, σ=18%, r=7%")

# =========================================================
elif menu == "Real Options":
    st.header("🏭 Real Options in Corporate Finance")
    st.markdown("""
## What are Real Options?

**Real options** apply options theory to **corporate investment decisions** —
the right but not obligation to take a business action.

| Real Option Type | Analogy | Description |
|---|---|---|
| **Option to Expand** | Call Option | Right to invest more if project succeeds |
| **Option to Abandon** | Put Option | Right to exit (sell) project if it fails |
| **Option to Delay** | Call Option | Right to wait before investing |
| **Option to Switch** | Complex | Change inputs/outputs based on market |
| **Option to Contract** | Put Option | Right to scale down operations |

## Why Standard DCF Misses Real Option Value

DCF: Static NPV — assumes decision is now-or-never

Real Option Value = NPV (DCF) + Option Premium

$$V_{project} = NPV_{static} + \\text{Real Option Value}$$

**Especially valuable when:**
- High uncertainty in future cash flows
- Management has flexibility to respond
- Project can be staged (invest in phases)

## Example: Mine Development

| DCF Analysis | Value |
|---|---|
| Static NPV | -₹50 Crore |
| Option to delay (gold price may rise) | +₹80 Crore |
| **Expanded NPV** | **+₹30 Crore** |

Decision: **Don't reject mine project** — real option value makes it positive!
""")
    st.subheader("🔢 Simple Real Option Valuation")
    col1, col2 = st.columns(2)
    with col1:
        pv_invest = st.number_input("PV of Investment Cost (₹ Cr)", value=100.0)
        pv_assets = st.number_input("PV of Project Assets (₹ Cr)", value=90.0)
        sigma_real = st.number_input("Volatility of Asset Value σ (%)", value=25.0)
        T_real = st.number_input("Time before must decide (years)", value=2.0)
        r_real = st.number_input("Risk-free Rate (%)", value=7.0)
    with col2:
        static_npv = pv_assets - pv_invest
        real_option_val = bsm(pv_assets, pv_invest, T_real, r_real/100, sigma_real/100, "call")
        expanded_npv = real_option_val

        st.metric("Static NPV", currency(static_npv))
        st.metric("Real Option Value (BSM)", f"₹{round(real_option_val,2)} Cr")
        st.metric("Expanded NPV", f"₹{round(expanded_npv,2)} Cr")

        if static_npv < 0 < expanded_npv:
            st.success("✅ Project rejected by DCF but VALUABLE with real option! Consider delaying.")
        elif expanded_npv > 0:
            st.success("✅ Project has positive expanded NPV — proceed or hold option")

# =========================================================
elif menu == "Step-by-Step Solver":
    st.header("🧠 Step-by-Step Solver")
    problem = st.selectbox("Choose Problem", [
        "BSM Call Price",
        "BSM Put Price",
        "Long Call Payoff & Profit",
        "Long Put Payoff & Profit",
        "Put-Call Parity — Find Put",
        "Implied Volatility (find σ)",
        "Delta Hedge Shares",
        "Bull Call Spread Payoff",
    ])

    if problem == "BSM Call Price":
        S=st.number_input("S₀",value=22000.0); K=st.number_input("K",value=22000.0)
        T=st.number_input("Days",value=30.0); r=st.number_input("r%",value=7.0); sigma=st.number_input("σ%",value=18.0)
        T_yr=T/365; d1=(np.log(S/K)+(r/100+0.5*(sigma/100)**2)*T_yr)/(sigma/100*np.sqrt(T_yr)); d2=d1-sigma/100*np.sqrt(T_yr)
        C=bsm(S,K,T_yr,r/100,sigma/100,"call")
        st.write("**Step 1:** d₁ = [ln(S/K)+(r+σ²/2)T]/(σ√T)")
        st.latex(f"d_1 = {round(d1,4)}")
        st.write("**Step 2:** d₂ = d₁ - σ√T")
        st.latex(f"d_2 = {round(d2,4)}")
        st.write("**Step 3:** C = S×N(d₁) - K×e⁻ʳᵀ×N(d₂)")
        st.success(f"Call = ₹{round(C,4)}")

    elif problem == "BSM Put Price":
        S=st.number_input("S₀",value=22000.0,key="bsm_put_S"); K=st.number_input("K",value=22000.0,key="bsm_put_K")
        T=st.number_input("Days",value=30.0,key="bsm_put_T"); r=st.number_input("r%",value=7.0,key="bsm_put_r"); sigma=st.number_input("σ%",value=18.0,key="bsm_put_s")
        T_yr=T/365; P=bsm(S,K,T_yr,r/100,sigma/100,"put"); C=bsm(S,K,T_yr,r/100,sigma/100,"call")
        st.write("**Method 1:** BSM directly or via Put-Call Parity")
        st.latex(f"P = C + Ke^{{-rT}} - S = {round(C,4)} + {round(K*np.exp(-r/100*T_yr),4)} - {S}")
        st.success(f"Put = ₹{round(P,4)}")

    elif problem == "Long Call Payoff & Profit":
        K=st.number_input("Strike K",value=22000.0); C=st.number_input("Premium C",value=300.0); ST=st.number_input("Spot at Expiry ST",value=22500.0)
        payoff=max(ST-K,0); profit=payoff-C
        st.write("**Payoff = max(ST-K, 0)**")
        st.latex(f"= max({ST}-{K}, 0) = {payoff}")
        st.write("**Profit = Payoff - Premium**")
        st.success(f"Profit = {payoff} - {C} = ₹{profit}")

    elif problem == "Long Put Payoff & Profit":
        K=st.number_input("Strike K",value=22000.0,key="pp_K"); P=st.number_input("Premium P",value=250.0); ST=st.number_input("Spot ST",value=21500.0)
        payoff=max(K-ST,0); profit=payoff-P
        st.write("**Payoff = max(K-ST, 0)**")
        st.latex(f"= max({K}-{ST}, 0) = {payoff}")
        st.success(f"Profit = {payoff} - {P} = ₹{profit}")

    elif problem == "Put-Call Parity — Find Put":
        C=st.number_input("Call C",value=350.0); S=st.number_input("S₀",value=22000.0,key="pcp_S")
        K=st.number_input("K",value=22000.0,key="pcp_K"); T=st.number_input("Days",value=30.0,key="pcp_T"); r=st.number_input("r%",value=7.0,key="pcp_r")
        PV_K=K*np.exp(-r/100*T/365); P=C+PV_K-S
        st.write("**P = C + PV(K) - S₀**")
        st.latex(f"P = {C} + {round(PV_K,4)} - {S} = {round(P,4)}")
        st.success(f"Put Price = ₹{round(P,4)}")

    elif problem == "Implied Volatility (find σ)":
        S=st.number_input("S₀",value=22000.0,key="iv_S"); K=st.number_input("K",value=22000.0,key="iv_K")
        T=st.number_input("Days",value=30.0,key="iv_T"); r=st.number_input("r%",value=7.0,key="iv_r")
        market_p=st.number_input("Market Price",value=350.0); opt_t=st.radio("Type",["call","put"],key="iv_t")
        try:
            iv=brentq(lambda s: bsm(S,K,T/365,r/100,s,opt_t)-market_p,0.001,9.99)*100
            st.write(f"**Find σ such that BSM({opt_t}) = ₹{market_p}**")
            st.success(f"Implied Volatility σ = {round(iv,4)}%")
        except: st.error("Cannot solve — check inputs")

    elif problem == "Delta Hedge Shares":
        S=st.number_input("S₀",value=22000.0,key="dh_S"); K=st.number_input("K",value=22000.0,key="dh_K")
        T=st.number_input("Days",value=30.0,key="dh_T"); r=st.number_input("r%",value=7.0,key="dh_r"); sigma=st.number_input("σ%",value=18.0,key="dh_s")
        n_opts=st.number_input("Options sold",value=2500.0)
        g=greeks(S,K,T/365,r/100,sigma/100)
        shares=g["delta_call"]*n_opts
        st.write(f"**Shares to buy = Δ × Options sold**")
        st.latex(f"= {round(g['delta_call'],4)} \\times {n_opts} = {round(shares,0)}")
        st.success(f"Buy {round(shares,0):.0f} shares to be delta-neutral")

    elif problem == "Bull Call Spread Payoff":
        K1=st.number_input("K₁",value=21800.0); K2=st.number_input("K₂",value=22200.0)
        C1=st.number_input("Premium K₁",value=450.0); C2=st.number_input("Premium K₂",value=200.0); ST=st.number_input("Spot ST",value=22100.0)
        net=C1-C2; payoff=max(ST-K1,0)-max(ST-K2,0); profit=payoff-net
        st.write("**Net Cost = C₁ - C₂**")
        st.latex(f"= {C1}-{C2} = {net}")
        st.write("**Payoff = max(ST-K₁,0) - max(ST-K₂,0)**")
        st.latex(f"= max({ST}-{K1},0) - max({ST}-{K2},0) = {payoff}")
        st.success(f"Profit = {payoff} - {net} = ₹{profit}")

# =========================================================
elif menu == "AI Hint System":
    st.header("🤖 AI Hint System")
    problems_h = {
        "Long Call Profit": {
            "q": "Bought call at K=₹500, Premium=₹25. ST=₹560. Find profit.",
            "correct": max(560-500,0)-25,
            "hints": ["Profit = max(ST-K,0) - Premium","= max(560-500,0) - 25","= 60 - 25"],
            "formula": r"Profit = max(560-500,0) - 25 = 35"
        },
        "Long Put Profit": {
            "q": "Bought put at K=₹500, Premium=₹20. ST=₹460. Find profit.",
            "correct": max(500-460,0)-20,
            "hints": ["Profit = max(K-ST,0) - Premium","= max(500-460,0) - 20","= 40 - 20"],
            "formula": r"Profit = max(500-460,0) - 20 = 20"
        },
        "Put-Call Parity": {
            "q": "C=₹30, S₀=₹500, K=₹500, r=8%, T=0.5yr. Find Put price (PCP).",
            "correct": 30 + 500*np.exp(-0.08*0.5) - 500,
            "hints": ["P = C + PV(K) - S₀","PV(K) = 500×e^(-0.08×0.5) = 500×0.9608 = 480.4","P = 30 + 480.4 - 500"],
            "formula": r"P = 30 + 480.4 - 500 = 10.4"
        }
    }
    sel = st.selectbox("Choose Problem", list(problems_h.keys()))
    prob = problems_h[sel]
    st.markdown(f"**Problem:** {prob['q']}")
    ans = st.number_input("Your Answer", value=0.0, key="opt_hint_ans")
    if st.button("Check"):
        correct=prob["correct"]
        if abs(ans-correct)<abs(correct)*0.02+0.5:
            st.success(f"✅ Correct! = {round(correct,4)}")
            st.balloons()
        else: st.error("❌ Use hints.")
    for i,h in enumerate(prob["hints"],1):
        if st.checkbox(f"Hint {i}",key=f"oph_{sel}_{i}"): st.info(f"💡 {h}")
    if st.checkbox("Show Solution",key=f"ops_{sel}"): st.latex(prob["formula"])

# =========================================================
elif menu == "Quiz Engine":
    st.header("📝 Options Quiz Engine")
    difficulty = st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])
    if "opt_quiz_gen" not in st.session_state or st.button("🔄 New Question"):
        if difficulty=="Beginner":
            st.session_state.opt_K=random.choice([400,500,600,800])
            st.session_state.opt_prem=random.choice([20,25,30,40])
            st.session_state.opt_ST=random.choice([450,520,580,620,700])
            st.session_state.opt_type=random.choice(["call","put"])
            st.session_state.opt_qtype="payoff"
        elif difficulty=="Intermediate":
            st.session_state.opt_C=random.choice([25,30,35,40])
            st.session_state.opt_S0=random.choice([400,500,600])
            st.session_state.opt_K_pcp=random.choice([400,500,600])
            st.session_state.opt_r=random.choice([6,7,8])
            st.session_state.opt_T=random.choice([0.25,0.5])
            st.session_state.opt_qtype="pcp"
        else:
            st.session_state.opt_S_bsm=random.choice([100,150,200])
            st.session_state.opt_K_bsm=random.choice([100,150,200])
            st.session_state.opt_T_bsm=random.choice([0.25,0.5])
            st.session_state.opt_r_bsm=7.0; st.session_state.opt_sig_bsm=random.choice([18,20,25])
            st.session_state.opt_qtype="bsm"
        st.session_state.opt_quiz_gen=True

    qtype=st.session_state.opt_qtype
    if qtype=="payoff":
        K=st.session_state.opt_K; prem=st.session_state.opt_prem; ST=st.session_state.opt_ST; otype=st.session_state.opt_type
        if otype=="call": correct=max(ST-K,0)-prem
        else: correct=max(K-ST,0)-prem
        st.markdown(f"**Long {otype.title()} Profit:**\nK=₹{K}, Premium=₹{prem}, ST=₹{ST}")
    elif qtype=="pcp":
        C=st.session_state.opt_C; S0=st.session_state.opt_S0; K_p=st.session_state.opt_K_pcp; r_p=st.session_state.opt_r; T_p=st.session_state.opt_T
        correct=C+K_p*np.exp(-r_p/100*T_p)-S0
        st.markdown(f"**Find Put (PCP):**\nC=₹{C}, S₀=₹{S0}, K=₹{K_p}, r={r_p}%, T={T_p}yr")
    else:
        S_b=st.session_state.opt_S_bsm; K_b=st.session_state.opt_K_bsm; T_b=st.session_state.opt_T_bsm; sig_b=st.session_state.opt_sig_bsm
        correct=bsm(S_b,K_b,T_b,0.07,sig_b/100,"call")
        st.markdown(f"**BSM Call Price:**\nS₀=₹{S_b}, K=₹{K_b}, T={T_b}yr, r=7%, σ={sig_b}%")

    ans=st.number_input("Your Answer",value=0.0,key="opt_quiz_ans")
    if st.button("Submit"):
        if abs(ans-correct)<max(0.5,abs(correct)*0.02):
            st.success(f"✅ Correct! = {round(correct,4)}")
            st.balloons()
        else: st.error(f"❌ Answer = {round(correct,4)}")

# =========================================================
elif menu == "Excel Formula Trainer":
    st.header("📊 Excel Formula Trainer")
    problems_ex = {
        "Long Call Payoff":{"desc":"K=500,ST=560","fn":"MAX","answer":"=MAX(560-500,0)","hint":"=MAX(ST-K,0)"},
        "Long Put Payoff":{"desc":"K=500,ST=440","fn":"MAX","answer":"=MAX(500-440,0)","hint":"=MAX(K-ST,0)"},
        "Long Call Profit":{"desc":"K=500,Premium=25,ST=560","fn":"MAX","answer":"=MAX(560-500,0)-25","hint":"=MAX(ST-K,0)-Premium"},
        "PCP — Find Put":{"desc":"C=30,S₀=500,K=500,r=8%,T=0.5","fn":"EXP","answer":"=30+500*EXP(-0.08*0.5)-500","hint":"=C+K*EXP(-r*T)-S0"},
        "BSM d1":{"desc":"S=22000,K=22000,r=7%,T=30d,σ=18%","fn":"LN/SQRT","answer":"=(LN(22000/22000)+(0.07+0.5*0.18^2)*(30/365))/(0.18*SQRT(30/365))","hint":"=(LN(S/K)+(r+0.5*sigma^2)*T)/(sigma*SQRT(T))"},
        "Bull Spread Max Profit":{"desc":"K1=21800,K2=22200,C1=450,C2=200","fn":"=","answer":"=(22200-21800)-(450-200)","hint":"=(K2-K1)-(C1-C2)"},
    }
    sel=st.selectbox("Choose Problem",list(problems_ex.keys()))
    prob=problems_ex[sel]
    st.markdown(f"**Problem:** {prob['desc']}")
    st.info(f"💡 Hint: `{prob['hint']}`")
    user_inp=st.text_input("Enter Excel Formula")
    if st.button("Validate"):
        if user_inp.startswith("=") or prob["fn"].upper() in user_inp.upper():
            st.success(f"✅ Reference: `{prob['answer']}`")
        else: st.error(f"Start with = and use {prob['fn']}")
    if st.checkbox("Show Answer"): st.code(prob["answer"],language="excel")

# =========================================================
elif menu == "Formula Cheat Sheet":
    st.header("📘 Options — Formula Cheat Sheet")
    formulas = """
FINANCIAL DERIVATIVES: OPTIONS — COMPLETE FORMULA REFERENCE
=============================================================

PAYOFFS AT EXPIRY
──────────────────────────────────────────────────────────────
1. Long Call Payoff  = max(ST - K, 0)
2. Long Call Profit  = max(ST - K, 0) - C
3. Short Call Profit = C - max(ST - K, 0)
4. Long Put Payoff   = max(K - ST, 0)
5. Long Put Profit   = max(K - ST, 0) - P
6. Short Put Profit  = P - max(K - ST, 0)

BREAK-EVEN POINTS
──────────────────────────────────────────────────────────────
7.  Long Call BEP = K + C (premium paid)
8.  Long Put BEP  = K - P (premium paid)
9.  Short Call BEP = K + C
10. Short Put BEP  = K - P

PUT-CALL PARITY (European)
──────────────────────────────────────────────────────────────
11. C - P = S₀ - K×e^(-rT)
12. P = C + K×e^(-rT) - S₀
13. C = P + S₀ - K×e^(-rT)
    Excel: =C+K*EXP(-r*T)-S0

BSM MODEL
──────────────────────────────────────────────────────────────
14. d₁ = [ln(S/K) + (r + σ²/2)T] / (σ√T)
15. d₂ = d₁ - σ√T
16. Call: C = S×N(d₁) - K×e^(-rT)×N(d₂)
17. Put:  P = K×e^(-rT)×N(-d₂) - S×N(-d₁)
    Excel: =NORM.S.DIST(d1,TRUE) for N(d1)

THE GREEKS
──────────────────────────────────────────────────────────────
18. Delta (Δ) Call = N(d₁)           [0 to +1]
19. Delta (Δ) Put  = N(d₁) - 1       [-1 to 0]
20. Gamma (Γ) = N'(d₁) / (S×σ×√T)   [same for call & put]
21. Vega (ν)  = S×N'(d₁)×√T / 100    [per 1% vol change]
22. Theta (Θ) Call = -(S×N'(d₁)×σ)/(2√T) - rK×e^(-rT)×N(d₂)
                    (divided by 365 for per-day)
23. Rho (ρ) Call = K×T×e^(-rT)×N(d₂) / 100

OPTION STRATEGIES — KEY METRICS
──────────────────────────────────────────────────────────────
24. Bull Call Spread:
    Net Cost = C₁ - C₂
    Max Profit = (K₂ - K₁) - Net Cost
    BEP = K₁ + Net Cost

25. Bear Put Spread:
    Net Cost = P₁ - P₂ (buy higher, sell lower)
    Max Profit = (K₁ - K₂) - Net Cost

26. Long Straddle:
    Net Cost = C + P (same strike ATM)
    BEPs: K ± (C+P)

27. Long Strangle:
    Buy OTM put (K₁) + OTM call (K₂), K₁ < K₂
    BEPs: K₁ - Net Cost and K₂ + Net Cost

28. Butterfly (Long):
    Buy K₁ Call, Sell 2×K₂ Call, Buy K₃ Call
    Max Profit = (K₂-K₁) - Net Cost
    Max Loss = Net Cost

29. Covered Call:
    Long Stock + Short Call
    Max Profit = (K - S₀) + C
    BEP = S₀ - C

30. Protective Put:
    Long Stock + Long Put
    Max Loss = S₀ - K + P (limited!)
    BEP = S₀ + P

31. Collar:
    Long Stock + Long Put (K₁) + Short Call (K₂)
    Range locked: K₁ to K₂

INTRINSIC & TIME VALUE
──────────────────────────────────────────────────────────────
32. Intrinsic Value (Call) = max(S - K, 0)
33. Intrinsic Value (Put)  = max(K - S, 0)
34. Time Value = Premium - Intrinsic Value

KEY RULES
──────────────────────────────────────────────────────────────
- Call buyer: Profit when ST > K + Premium
- Put buyer: Profit when ST < K - Premium
- Option seller always RECEIVES premium upfront
- Seller has UNLIMITED risk (except for puts: limited to K)
- Higher σ → Higher premium (both call and put)
- Time decay (Theta): premium falls as expiry approaches
- ATM options have highest time value and gamma
- Delta ≈ probability of finishing ITM
- Long call = bullish | Long put = bearish
- Short call = neutral/bearish | Short put = neutral/bullish
=============================================================
"""
    st.text_area("Formula Reference", formulas, height=700)
    st.download_button("📥 Download", data=formulas, file_name="Options_Formulas.txt")

# =========================================================
elif menu == "Common Student Mistakes":
    st.header("⚠️ Common Student Mistakes in Options")
    mistakes = pd.DataFrame({
        "Mistake": [
            "Long put payoff = max(ST-K,0) — WRONG",
            "Put BEP = K + Premium — WRONG",
            "Option buyer must exercise — WRONG",
            "Higher stock price always good for puts",
            "Option price = Intrinsic Value only",
            "Short call profit is unlimited — WRONG",
            "BSM: using % for r and σ (not decimal)",
            "Put-Call Parity: forgetting to discount K",
            "Straddle profits only on big upward move",
            "Delta is constant — WRONG (Gamma effect)",
        ],
        "Correct Approach": [
            "Long PUT = max(K-ST, 0). Put profits when price FALLS below K.",
            "Put BEP = K - Premium. Long put profits when ST < K - Premium.",
            "Buyer has RIGHT not obligation. Never exercise OTM option (let it expire worthless).",
            "Higher stock price HURTS put buyers. Put value falls as stock rises (delta negative).",
            "Premium = Intrinsic + TIME VALUE. OTM options have zero intrinsic but still have time value.",
            "Short call: Max profit = premium received (limited). Loss is unlimited if stock rises sharply.",
            "d₁ = [ln(S/K)+(r+σ²/2)T]/(σ√T) — r=0.07 not 7, σ=0.18 not 18 in the formula.",
            "PCP: P = C + K×e^(-rT) - S₀. Must discount K to present value (K×e^(-rT)).",
            "Straddle profits on BIG MOVE in EITHER direction. Profits if |move| > total premium paid.",
            "Delta changes as spot moves (Gamma). Near expiry ATM options: delta changes rapidly.",
        ]
    })
    st.table(mistakes)

# =========================================================
elif menu == "Advanced Quiz Bank":
    st.header("📝 Advanced Quiz Bank")
    level = st.selectbox("Difficulty", ["Beginner","Intermediate","Advanced"])

    if level == "Beginner":
        st.markdown("""
**Problem:** Nifty = 22000. Buy call at K=22200 for ₹180. Buy put at K=21800 for ₹160.
(a) Strategy name  (b) Net cost  (c) Upper BEP  (d) Lower BEP
""")
        net=180+160; upper=22200+net; lower=21800-net
        c1,c2,c3,c4=st.columns(4)
        choice=c1.radio("(a) Strategy:",["Straddle","Strangle","Bull Spread","Collar"])
        c2.number_input("(b) Net Cost",value=0.0,step=1.0,key="aqb_beg_nc")
        c3.number_input("(c) Upper BEP",value=0.0,step=1.0,key="aqb_beg_ub")
        c4.number_input("(d) Lower BEP",value=0.0,step=1.0,key="aqb_beg_lb")
        if st.button("Evaluate",key="beg_btn"):
            a2=st.session_state.aqb_beg_nc; a3=st.session_state.aqb_beg_ub; a4=st.session_state.aqb_beg_lb
            if choice=="Strangle" and abs(a2-net)<1 and abs(a3-upper)<1 and abs(a4-lower)<1:
                st.success(f"✅ Strangle, Net=₹{net}, Upper={upper}, Lower={lower}")
                st.balloons()
            else: st.error(f"Strangle | Net=₹{net} | Upper={upper} | Lower={lower}")

    elif level == "Intermediate":
        st.markdown("""
**Problem:** S₀=₹500, K=₹500, T=0.5yr, r=8%, σ=25%.
(a) BSM Call Price  (b) Put Price (via PCP)  (c) Delta of Call
""")
        S_q=500; K_q=500; T_q=0.5; r_q=0.08; sig_q=0.25
        C_q=bsm(S_q,K_q,T_q,r_q,sig_q,"call")
        P_q=C_q+K_q*np.exp(-r_q*T_q)-S_q
        g_q=greeks(S_q,K_q,T_q,r_q,sig_q)
        c1,c2,c3=st.columns(3)
        c1.number_input("(a) Call Price (₹)",value=0.0,step=0.01,key="aqb_int_c")
        c2.number_input("(b) Put Price (₹)",value=0.0,step=0.01,key="aqb_int_p")
        c3.number_input("(c) Call Delta",value=0.0,step=0.001,key="aqb_int_d")
        if st.button("Evaluate",key="int_btn"):
            a1=st.session_state.aqb_int_c; a2=st.session_state.aqb_int_p; a3=st.session_state.aqb_int_d
            if abs(a1-C_q)<0.5 and abs(a2-P_q)<0.5 and abs(a3-g_q["delta_call"])<0.01:
                st.success(f"✅ Call=₹{round(C_q,2)}, Put=₹{round(P_q,2)}, Delta={round(g_q['delta_call'],4)}")
                st.balloons()
            else: st.error(f"Call=₹{round(C_q,2)} | Put=₹{round(P_q,2)} | Delta={round(g_q['delta_call'],4)}")

    elif level == "Advanced":
        st.markdown("""
**Problem:** Bull Call Spread + Delta Hedge:
- Buy Nifty 22000 Call at ₹380, Sell Nifty 22400 Call at ₹140
- Nifty = 22000, σ=18%, T=30d, r=7%

(a) Net Debit  (b) Max Profit  (c) BEP
(d) Delta of long 22000 call (BSM)
(e) Delta of short 22400 call
(f) Net delta of spread per unit
""")
        C1=380; C2=140; K1=22000; K2=22400; S_adv=22000; T_adv=30/365; r_adv=0.07; sig_adv=0.18
        net_d=C1-C2; max_p=(K2-K1)-net_d; bep_adv=K1+net_d
        g1=greeks(S_adv,K1,T_adv,r_adv,sig_adv); g2=greeks(S_adv,K2,T_adv,r_adv,sig_adv)
        net_delta=g1["delta_call"]-g2["delta_call"]
        c1,c2,c3=st.columns(3)
        c1.number_input("(a) Net Debit",value=0.0,step=1.0,key="aqb_adv_nd")
        c2.number_input("(b) Max Profit",value=0.0,step=1.0,key="aqb_adv_mp")
        c3.number_input("(c) BEP",value=0.0,step=1.0,key="aqb_adv_bep")
        c4,c5,c6=st.columns(3)
        c4.number_input("(d) Delta 22000C",value=0.0,step=0.001,key="aqb_adv_d1")
        c5.number_input("(e) Delta 22400C",value=0.0,step=0.001,key="aqb_adv_d2")
        c6.number_input("(f) Net Delta",value=0.0,step=0.001,key="aqb_adv_nd2")
        if st.button("Evaluate",key="adv_btn"):
            a1=st.session_state.aqb_adv_nd;a2=st.session_state.aqb_adv_mp;a3=st.session_state.aqb_adv_bep
            a4=st.session_state.aqb_adv_d1;a5=st.session_state.aqb_adv_d2;a6=st.session_state.aqb_adv_nd2
            if all([abs(a1-net_d)<1,abs(a2-max_p)<1,abs(a3-bep_adv)<1,
                    abs(a4-g1["delta_call"])<0.01,abs(a5-g2["delta_call"])<0.01,abs(a6-net_delta)<0.01]):
                st.success(f"✅ ND=₹{net_d}, MP=₹{max_p}, BEP={bep_adv}, Δ1={round(g1['delta_call'],4)}, Δ2={round(g2['delta_call'],4)}, Net Δ={round(net_delta,4)}")
                st.balloons()
            else:
                st.error(f"ND=₹{net_d}|MP=₹{max_p}|BEP={bep_adv}|Δ1={round(g1['delta_call'],4)}|Δ2={round(g2['delta_call'],4)}|Net Δ={round(net_delta,4)}")

# =========================================================
elif menu == "Progress Tracker":
    st.header("📈 Progress Tracker")
    if "opt_completed" not in st.session_state: st.session_state.opt_completed=[]
    if "opt_scores" not in st.session_state: st.session_state.opt_scores=[]
    all_modules=["Call Options — Mechanics","Put Options — Mechanics","Moneyness — ITM ATM OTM",
                 "Payoff & Profit Diagrams","Option Premium Components","Put-Call Parity",
                 "Black-Scholes-Merton (BSM) Model","The Greeks — Delta",
                 "The Greeks — Gamma Vega Theta Rho","Greeks Dashboard","Binomial Option Pricing",
                 "Bull Call Spread","Bear Put Spread","Straddle & Strangle","Butterfly Spread",
                 "Covered Call","Protective Put","Collar Strategy",
                 "Implied Volatility & VIX","Delta Hedging","Indian Options Market","Real Options"]
    selected=st.multiselect("Mark completed:",all_modules,default=st.session_state.opt_completed)
    st.session_state.opt_completed=selected
    col1,col2=st.columns(2)
    with col1: topic=st.selectbox("Quiz Topic",["Payoffs","BSM","Greeks","Strategies","PCP","IV"])
    with col2: score=st.number_input("Score (%)",0,100,75,key="opt_score_inp")
    if st.button("Log Score"):
        st.session_state.opt_scores.append({"topic":topic,"score":score})
        st.success("Logged!")
    n_done=len(selected); n_total=len(all_modules)
    st.metric("Modules Completed",f"{n_done}/{n_total}")
    st.progress(n_done/n_total)
    if st.session_state.opt_scores:
        avg=sum(s["score"] for s in st.session_state.opt_scores)/len(st.session_state.opt_scores)
        st.metric("Average Score",f"{round(avg,1)}%")
    if n_done==n_total:
        st.success("🏆 All modules complete!")
        st.balloons()

# =========================================================
elif menu == "Case-Based Learning":
    st.header("📚 Case Study: Infosys Earnings — Options Strategy")
    st.markdown("""
## Background

Infosys (INFY) is about to announce quarterly results in 3 days.
Current stock price = ₹1,500. You expect a big move but are unsure of direction.

## Option Chain Data (3-day expiry)

| Strike | Call Premium | Put Premium |
|---|---|---|
| 1,450 | ₹62 | ₹8 |
| 1,500 | ₹35 | ₹30 |
| 1,550 | ₹12 | ₹58 |
""")
    strategy_cs = st.radio("Choose your strategy:", [
        "Long Straddle at 1500",
        "Long Strangle (1450 put + 1550 call)",
        "Bull Call Spread (1500-1550)",
        "Buy 1500 Call only"
    ])

    if strategy_cs == "Long Straddle at 1500":
        net=35+30; bep_up=1500+net; bep_dn=1500-net
        st.metric("Net Cost",f"₹{net}"); st.metric("Upper BEP",f"₹{bep_up}"); st.metric("Lower BEP",f"₹{bep_dn}")
        st.success(f"Profit if Infosys moves by more than ₹{net} in either direction. Max loss = ₹{net} if stock stays at exactly ₹1500.")
    elif strategy_cs == "Long Strangle (1450 put + 1550 call)":
        net=12+8; bep_up=1550+net; bep_dn=1450-net
        st.metric("Net Cost",f"₹{net}"); st.metric("Upper BEP",f"₹{bep_up}"); st.metric("Lower BEP",f"₹{bep_dn}")
        st.success(f"Cheaper than straddle (₹{net} vs ₹65) but needs bigger move. Profits if stock goes above ₹{bep_up} or below ₹{bep_dn}.")
    elif strategy_cs == "Bull Call Spread (1500-1550)":
        net=35-12; max_p=50-net; bep=1500+net
        st.metric("Net Debit",f"₹{net}"); st.metric("Max Profit",f"₹{max_p}"); st.metric("BEP",f"₹{bep}")
        st.info("Bullish directional bet. Capped profit at ₹1550. Use if you expect moderate rise, not uncertainty.")
    else:
        prem=35; bep=1500+prem
        st.metric("Premium Paid",f"₹{prem}"); st.metric("BEP",f"₹{bep}")
        st.warning("Pure bullish bet. Full upside but lose entire premium if Infosys falls or stays flat.")

    st.subheader("Earnings Outcome Analysis")
    actual_move = st.slider("Actual Infosys price after results (₹)", 1350, 1650, 1500)
    if strategy_cs == "Long Straddle at 1500":
        pnl = max(actual_move-1500,0)+max(1500-actual_move,0) - 65
    elif strategy_cs == "Long Strangle (1450 put + 1550 call)":
        pnl = max(actual_move-1550,0)+max(1450-actual_move,0) - 20
    elif strategy_cs == "Bull Call Spread (1500-1550)":
        pnl = max(actual_move-1500,0)-max(actual_move-1550,0) - 23
    else:
        pnl = max(actual_move-1500,0) - 35

    st.metric("Your Strategy P&L", f"₹{round(pnl,2)}")
    if pnl > 0: st.success(f"✅ Profit of ₹{round(pnl,2)} per lot × 300 shares = ₹{round(pnl*300,0):.0f}")
    elif pnl < 0: st.error(f"❌ Loss of ₹{abs(round(pnl,2))} per lot = ₹{round(abs(pnl)*300,0):.0f}")
    else: st.info("Break-even")

    st.subheader("Key Lessons")
    for l in ["Earnings = volatility events → straddle/strangle are natural fits",
              "Strangle is cheaper but needs a bigger move — use when expecting extreme reaction",
              "Always compare net cost vs historical earnings move range",
              "India VIX spikes before earnings → premiums inflate (IV expansion)",
              "After results: IV collapses ('IV crush') → option values fall even if price moves correctly",
              "Sell premium AFTER results, not before (to benefit from IV crush)"]:
        st.markdown(f"- {l}")
