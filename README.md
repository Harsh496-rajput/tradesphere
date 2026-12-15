# TradeSphere

Practice hypothetical buy/sell bookkeeping without real market transactions.

## Overview and existing setup

Virtual paper trading with manually entered hypothetical prices, holdings and history. No live market feed.

## Run locally
Serve the repository with a static HTTP server, or open index.html for basic functionality. 

## Deploy on Vercel
Import this repository, select Other as the framework preset, leave build and install commands empty, and serve the repository root. No dependencies or environment variables are required.

## Scope
Browser-only prototype. No server, account system, shared database or cloud synchronization. Browser end-to-end tests and live deployment have not been performed.

## Technology stack

HTML, CSS, JavaScript and local browser storage.

## System architecture

```mermaid
flowchart TD
    N0["Manually entered hypothetical price"] --> N1
    N1["Virtual trade validation"] --> N2
    N2["Simulated holdings and history"] --> N3
    N3["Portfolio calculations"] --> N4
    N4["Local simulator display"]
```

## Application workflow

```mermaid
flowchart LR
    N0["Enter hypothetical asset and price"] --> N1
    N1["Choose virtual buy or sell"] --> N2
    N2["Specify quantity"] --> N3
    N3["Update simulated holdings"] --> N4
    N4["Review trade history"]
```

## How to use

1. Enter hypothetical asset and price.
2. Choose virtual buy or sell.
3. Specify quantity.
4. Update simulated holdings.
5. Review trade history.

## Project structure

```text
tradesphere/
├── README.md
└── index.html
```

## Suggested verification checklist

- [ ] Simulate a purchase and sale at known prices.
- [ ] Check holdings and history.
- [ ] Confirm no real money, live quotes or brokerage integration.

This is a reproducible checklist for local verification; the documentation update does not claim that these tests were executed.

## Repository and portfolio

[Source code](https://github.com/Harsh496-rajput/tradesphere) · [Harsh Raj portfolio](https://www.harshrajportfolio.in/)
