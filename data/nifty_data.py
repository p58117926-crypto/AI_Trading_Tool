import yfinance as yf

def get_nifty_data():
    nifty = yf.Ticker("^NSEI")
    data = nifty.history(period="1d", interval="5m")
    return data