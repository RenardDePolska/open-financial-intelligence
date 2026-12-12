import unittest
from finance import calculate

class FinanceTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(company='Example', market_cap='500', debt='200', cash='100', ebitda='80', revenue='400')
    def test_metrics(self):
        result = calculate(self.row)
        self.assertEqual(result['enterprise_value'], '600')
        self.assertEqual(result['ev_ebitda'], '7.50')
        self.assertEqual(result['net_debt_ebitda'], '1.25')
        self.assertEqual(result['ebitda_margin_pct'], '20.00')
    def test_negative_ebitda(self):
        self.row['ebitda'] = '-20'
        self.assertEqual(calculate(self.row)['ev_ebitda'], 'N/M')
    def test_zero_revenue(self):
        self.row['revenue'] = '0'
        self.assertEqual(calculate(self.row)['ebitda_margin_pct'], 'N/M')
    def test_invalid(self):
        self.row['cash'] = 'NaN'
        with self.assertRaises(ValueError):
            calculate(self.row)
    def test_negative_ev(self):
        self.row['cash'] = '1000'
        self.assertEqual(calculate(self.row)['ev_ebitda'], 'N/M')

if __name__ == '__main__':
    unittest.main()
