"""Test universe: large, liquid NSE stocks with sector tags.

WARNING (survivorship bias): this is a list of TODAY's large caps. Stocks that were
big in 2010 but later collapsed or were delisted are missing, and today's winners
are included from the start. This inflates backtest results. Treat results as an
upper bound, not an estimate.
"""
SECTORS = {
    "FIN": ["HDFCBANK", "ICICIBANK", "KOTAKBANK", "AXISBANK", "SBIN", "INDUSINDBK", "BAJFINANCE",
            "BAJAJFINSV", "HDFCLIFE", "SBILIFE", "ICICIGI", "SHRIRAMFIN", "CHOLAFIN", "PFC", "RECLTD",
            "BANKBARODA", "PNB", "CANBK", "MUTHOOTFIN", "LICHSGFIN"],
    "IT": ["TCS", "INFY", "WIPRO", "HCLTECH", "TECHM", "LTIM", "PERSISTENT", "COFORGE", "MPHASIS"],
    "ENERGY": ["RELIANCE", "ONGC", "IOC", "BPCL", "GAIL", "NTPC", "POWERGRID", "TATAPOWER", "COALINDIA"],
    "CONSUMER": ["HINDUNILVR", "ITC", "NESTLEIND", "BRITANNIA", "DABUR", "MARICO", "GODREJCP", "COLPAL",
                 "TATACONSUM", "TITAN", "ASIANPAINT", "BERGEPAINT", "PIDILITIND", "TRENT", "DMART"],
    "AUTO": ["MARUTI", "M&M", "BAJAJ-AUTO", "HEROMOTOCO", "EICHERMOT", "TVSMOTOR", "ASHOKLEY",
             "BOSCHLTD", "MRF", "BHARATFORG"],
    "PHARMA": ["SUNPHARMA", "DRREDDY", "CIPLA", "DIVISLAB", "LUPIN", "AUROPHARMA", "TORNTPHARM",
               "ZYDUSLIFE", "APOLLOHOSP", "BIOCON"],
    "METALS": ["TATASTEEL", "JSWSTEEL", "HINDALCO", "VEDL", "SAIL", "NMDC", "JINDALSTEL"],
    "MATERIALS": ["ULTRACEMCO", "GRASIM", "SHREECEM", "AMBUJACEM", "ACC", "UPL", "SRF", "PIIND"],
    "INDUSTRIAL": ["LT", "SIEMENS", "ABB", "BEL", "HAL", "BHEL", "CUMMINSIND", "HAVELLS", "VOLTAS",
                   "POLYCAB", "ADANIPORTS", "ADANIENT"],
    "OTHER": ["BHARTIARTL", "INDUSTOWER", "DLF", "GODREJPROP", "INDHOTEL", "IRCTC"],
}
SECTOR_OF = {s: sec for sec, names in SECTORS.items() for s in names}
SYMBOLS = list(SECTOR_OF)
INDEX = "^NSEI"            # Nifty 50 price index (regime filter)
