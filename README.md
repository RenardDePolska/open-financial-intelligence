# Open Financial Intelligence

An early-stage open-source toolkit for reproducible corporate valuation and financial benchmarking. The goal is to make basic financial calculations accessible to independent researchers without relying on paid financial terminals.

## Current features

- Read a local CSV of company financial inputs.
- Calculate net debt, simplified enterprise value, EV/EBITDA, net debt/EBITDA and EBITDA margin.
- Flag non-meaningful ratios when denominators are nonpositive; negative enterprise value also makes EV/EBITDA N/M in this toolkit.
- Export a CSV for further analysis in a spreadsheet.

## Quick start

Requires Python 3.9 or newer; no third-party dependencies.

```sh
python finance.py sample.csv results.csv
python -m unittest -v
```

The sample data is fictional. Inputs must share a common currency and unit scale, and financial periods and valuation dates should be consistent across companies. EBITDA should be defined consistently across peers. Enterprise value is simplified to market capitalization plus debt less cash; preferred stock, minority interests and other adjustments are not yet included. This is an analytical utility, not investment advice.

## Roadmap (not implemented)

- SEC public filing extraction and source provenance.
- Additional capital structure and valuation adjustments.
- Industry-specific peer benchmarking and financial period normalization.
- Expanded validation, documentation and regression tests.

## Contributing

Issues and pull requests proposing improvements, reproducible examples or tests are welcome. Use public or synthetic data only. Do not submit confidential employer information, restricted datasets or credentials.

## License

MIT (see LICENSE in the published repository).
