# Paper Replay Checks
Run python3 -m unittest -v and python3 integrity.py. Python 3.10+.
Use python3 integrity.py events.json for a synthetic fill list in the format of
fixture(). Exit 1 indicates findings. Initial cash is 1000. Quantity is signed
and integral. Price, fees and cash are decimal strings in one currency.
Indices are ordered bar numbers. Same-bar execution is a violation of the
example policy. No leverage, short positions, partial settlements or FX.
prefix_check compares a deterministic signal with shorter histories and
flags changed end values. This quadratic check cannot prove the absence of
lookahead. Execution of arbitrary strategy code is not provided. No broker,
network, market data, forecasts or investment recommendations. Licensed under MIT.
