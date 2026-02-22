import yfinance as yf
import time
import sys

def check_market():
    ticker = "AAPL" # Apple ka price test ke liye
    print(f"--- {ticker} ka data check kar raha hoon ---")
    try:
        # Ticker fetch karte waqt 10 second ka limit
        data = yf.download(ticker, period="1d", interval="1m", timeout=10, progress=False)
        
        if not data.empty:
            price = data['Close'].iloc[-1]
            print(f"✅ RESULT: {ticker} Price is {price:.2f} USD")
        else:
            print("⚠️ Data empty hai. Shayad market band hai ya IP block hai.")
            
    except Exception as e:
        print(f"❌ Error aaya: {e}")

if __name__ == "__main__":
    print("🚀 Bot Started! (Trial Run)")
    # Sirf 5 baar check karega taaki tu result dekh sake
    for i in range(5):
        check_market()
        print("Wait 5 seconds...\n")
        time.sleep(5)
    print("Trial Finished.")