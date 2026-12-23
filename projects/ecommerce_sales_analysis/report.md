# E-commerce sales analysis report

## Scope

The Online Retail II workbook contains UK online retail transactions across two periods. This project combines both sheets and preserves the raw workbook in `data/raw/`.

## Cleaning policy

The pipeline standardizes dates, numeric fields, invoice and stock-code text, and derives `Revenue`, `IsSale`, `IsReturn`, and `IsCancellation`. Exact duplicate rows are removed after recording their count. Rows with missing customer IDs remain in the product and country analysis. Cancellation and return rows remain in the cleaned export and are reported separately.

## Results

Run `python -m src.analysis --input data/raw/online_retail_II.xlsx --output data/processed` to regenerate the CSV summaries. The numbers in the results section are generated from the attached workbook rather than entered manually.

## Business interpretation

Use the generated charts to compare monthly revenue, concentration among products and countries, transaction-value spread, and the relationship between quantity, price, and revenue. Returns and cancellations are operational signals and should be monitored separately from gross sales.
