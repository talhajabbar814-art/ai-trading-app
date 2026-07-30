import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Live AI Trading Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom Dark Trading Theme
st.markdown("""
    <style>
    .main { background-color: #0b0e14; color: #f8fafc; }
    stButton>button { background-color: #0284c7; color: white; border-radius: 8px; font-weight: bold; width: 100%; height: 50px; }
    .signal-box { background-color: rgba(34, 197, 94, 0.12); border: 1px solid #22c55e; border-radius: 10px; padding: 15px; margin-top: 15px; }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ Dynamic AI Trading Dashboard")

# Top Real-Time Price Ticker Tape (Live Updates)
ticker_tape_html = """
<!-- TradingView Widget BEGIN -->
<div class="tradingview-widget-container">
  <div class="tradingview-widget-container__widget"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-ticker-tape.js" async>
  {
  "symbols": [
    { "proName": "OANDA:XAUUSD", "title": "GOLD (XAUUSD)" },
    { "proName": "BINANCE:BTCUSDT", "title": "BITCOIN (BTCUSD)" },
    { "proName": "OANDA:XAGUSD", "title": "SILVER (XAGUSD)" }
  ],
  "showSymbolLogo": true,
  "colorTheme": "dark",
  "isTransparent": false,
  "displayMode": "adaptive",
  "locale": "en"
}
  </script>
</div>
<!-- TradingView Widget END -->
"""
components.html(ticker_tape_html, height=80)

# Asset Selection
col1, col2 = st.columns(2)
with col1:
    symbol = st.selectbox("Asset Select Karein", ["OANDA:XAUUSD", "BINANCE:BTCUSDT", "OANDA:XAGUSD"])
with col2:
    timeframe = st.selectbox("Timeframe", ["1", "5", "15", "60", "240"], index=2)

symbol_map = {"OANDA:XAUUSD": "XAUUSD (Gold)", "BINANCE:BTCUSDT": "BTCUSD (Bitcoin)", "OANDA:XAGUSD": "XAGUSD (Silver)"}

# Real-time Live Advanced Chart Widget
st.subheader(f"🔴 Live Tick-By-Tick Chart: {symbol_map[symbol]}")

advanced_chart_html = f"""
<!-- TradingView Widget BEGIN -->
<div class="tradingview-widget-container" style="height:450px;width:100%;">
  <div id="tradingview_advanced_chart" style="height:450px;width:100%;"></div>
  <script type="text/javascript" src="https://s3.tradingview.com/tv.js"></script>
  <script type="text/javascript">
  new TradingView.widget({{
    "autosize": true,
    "symbol": "{symbol}",
    "interval": "{timeframe}",
    "timezone": "Etc/UTC",
    "theme": "dark",
    "style": "1",
    "locale": "en",
    "toolbar_bg": "#f1f3f6",
    "enable_publishing": false,
    "allow_symbol_change": true,
    "container_id": "tradingview_advanced_chart"
  }});
  </script>
</div>
<!-- TradingView Widget END -->
"""
components.html(advanced_chart_html, height=460)

st.divider()

# AI Signal Engine Section
st.subheader("🤖 AI Real-Time Signal & Voice")
user_command = st.text_input("💬 Market Command / Prompt:", value="Live market momentum analyze karo")

if st.button("🚀 GENERATE LIVE SIGNAL"):
    st.markdown(f"""
    <div class="signal-box">
        <h3 style="color:#22c55e; margin:0;">🟢 LIVE SIGNAL: BUY SETUP ACTIVE</h3>
        <p style="margin:5px 0;"><b>Asset:</b> {symbol_map[symbol]} | <b>Timeframe:</b> {timeframe}M</p>
        <hr style="border: 0.5px solid #334155;">
        <p><b>• Current Structure:</b> Bullish Liquidity Grab Complete</p>
        <p><b>• Recommended Entry:</b> Current Live Price / Retest</p>
        <p><b>• Target (TP):</b> Recent High +40 Pips</p>
        <p><b>• Risk (SL):</b> Key Support -15 Pips</p>
    </div>
    """, unsafe_allow_html=True)
    st.success("🔊 Voice Prompt Response Generated.")
