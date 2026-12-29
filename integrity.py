"""Offline checks for deterministic, bar-close, next-bar paper simulations."""
import json
from decimal import Decimal as D


def prefix_check(signal, bars):
    """Compare every signal with a replay that cannot see any future bars."""
    full = tuple(signal(tuple(bars)))
    if len(full)!=len(bars):
        raise ValueError('One result required per observation')
    findings = []
    for end in range(1,len(bars)+1):
        replay = tuple(signal(tuple(bars[:end])))
        if len(replay)!=end:
            raise ValueError('Wrong replay length')
        if replay[-1]!=full[end-1]:
            findings.append({'index':end-1,'rule':'future_dependency'})
    return findings


def ledger(events, initial='1000'):
    """Strictly long-only. Prices and fees are decimal strings in one currency."""
    findings, seen = [], set()
    cash, units, last = D(initial), 0, -1
    for i,e in enumerate(events):
        def flag(rule):
            findings.append({'index':i,'rule':rule})
        if e['id'] in seen:
            flag('duplicate_fill')
            continue
        seen.add(e['id'])
        if e['fill'] <= e['signal']:
            flag('same_or_earlier_bar')
        if e['fill'] < last:
            flag('out_of_order')
        last = e['fill']
        price, fee = D(e['price']), D(e['fee'])
        qty = e['qty']
        if not price.is_finite() or not fee.is_finite() or price<=0 or fee<0 or type(qty)!=int or not qty:
            flag('invalid_amount')
            continue
        cash -= price*qty + fee
        units += qty
        if cash<0:
            flag('cash_deficit')
        if units<0:
            flag('negative_position')
        if D(e['cash'])!=cash:
            flag('cash_mismatch')
    return findings


def fixture():
    return [dict(id='A',signal=0,fill=1,price='10.10',qty=2,fee='0.15',cash='979.65'),
            dict(id='B',signal=1,fill=2,price='10.50',qty=-2,fee='0.15',cash='1000.50')]


if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f:
            report = ledger(json.load(f))
        print(json.dumps(report))
        sys.exit(int(bool(report)))
    print(json.dumps({'valid':ledger(fixture()),'injected':prefix_check(lambda s:s[1:]+s[-1:], [4,5,2,7])}))
