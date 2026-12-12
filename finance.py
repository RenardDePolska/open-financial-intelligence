"""Calculate transparent valuation and leverage metrics from a local CSV."""
import argparse
import csv
from decimal import Decimal, InvalidOperation

FIELDS = ('company', 'market_cap', 'debt', 'cash', 'ebitda', 'revenue')

def calculate(row):
    """All monetary inputs must use the same currency and scale."""
    values = {k: Decimal(row[k]) for k in FIELDS[1:]}
    if not all(v.is_finite() for v in values.values()):
        raise ValueError('Non-finite monetary input')
    if any(values[k] < 0 for k in ('market_cap', 'debt', 'cash', 'revenue')):
        raise ValueError('Market cap, debt, cash and revenue must be nonnegative')
    net_debt = values['debt'] - values['cash']
    ev = values['market_cap'] + net_debt
    ebitda = values['ebitda']
    revenue = values['revenue']
    def ratio(n, d):
        return str(round(n/d, 2)) if d > 0 else 'N/M'
    return {'company': row['company'], 'net_debt': str(net_debt),
            'enterprise_value': str(ev), 'ev_ebitda': ratio(ev, ebitda) if ev >= 0 else 'N/M',
            'net_debt_ebitda': ratio(net_debt, ebitda),
            'ebitda_margin_pct': ratio(ebitda*100, revenue)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Input CSV')
    parser.add_argument('output', help='Output CSV')
    args = parser.parse_args()
    with open(args.input, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            parser.error('Required CSV columns: ' + ', '.join(FIELDS))
        results = []
        for i, row in enumerate(reader, start=2):
            try:
                results.append(calculate(row))
            except (ValueError, InvalidOperation, TypeError) as exc:
                parser.error(f'Invalid input at row {i}: {exc}')
    with open(args.output, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['company','net_debt','enterprise_value','ev_ebitda','net_debt_ebitda','ebitda_margin_pct'])
        writer.writeheader()
        writer.writerows(results)

if __name__ == '__main__':
    main()
