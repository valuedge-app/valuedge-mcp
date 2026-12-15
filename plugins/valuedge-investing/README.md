# Investing & Stock Research by ValuEdge

Start with a stock, a question or your own numbers. Find an investment idea with the stock screener, test the price against company financial data, then see how much of the business you already own through an ETF. Return after the next earnings release to see what changed.

ValuEdge brings **108 research skills** and **16 ValuEdge connections** to Claude. You can work through a hypothetical case without an account. Connect the service relevant to your question for supported market or personal data. Some features require a paid ValuEdge plan.

## Try one question

- **Stock analysis** — “Research Microsoft. Give me the strongest case against my thesis and the one figure I should check next quarter.”
- **Stock screener** — “Find profitable US stocks with a positive margin of safety. Show the filters, coverage and up to three matches. Stop there.”
- **Financial data** — “Compare the last two comparable fiscal years of revenue, operating margin and cash generation for two companies. Flag any restatements.”
- **ETF overlap** — “Using these weights, how much of my investments depends on the same issuer? Show uncovered exposure.”
- **Stock market** — “What moved the market in the latest available session? Separate reported news from possible explanations.”
- **Stock scanner** — “Look for daily trend pullbacks. Which conditions were met at the last completed close?”
- **Technical analysis** — “Do momentum and relative strength agree on this chart? Tell me what would invalidate the pattern.”
- **Trading journal** — “Compare last month with the preceding month. Separate closed-trade P&L from deposits and show how fees change the result.”

## A five-minute investment review

**What must be true at this price?** Try “A hypothetical company earns 5 per diluted share and trades at 100. Assume no dividends, a five-year horizon and a flat share price. What happens if its exit P/E falls from 20 to 15?”

| Exit P/E | EPS required in year five | Required annual EPS growth |
| --- | ---: | ---: |
| 20× | 5.00 | 0.00% |
| 15× | 6.67 | 5.92% |

The lower multiple requires roughly a third more earnings per share just to preserve the price. The arithmetic uses 100 divided by the exit multiple, then compounds from 5 for five years. This is a conditional hurdle. To judge its plausibility, look at changes in revenue, margins and diluted shares separately.

For a deeper review, ask “What evidence would disprove that growth assumption?” The investing research workflow separates operating performance from valuation and checks the strongest counterargument. You can explore the original exercises on owner earnings, margin of safety, incremental returns, trend confirmation and backtest selection bias. The reading notes give attribution. No investor or trader endorses the results.

## Make the next review easier

1. Start with one question. The relevant skill can use supplied numbers or a supported ValuEdge lookup. A dated answer identifies the source, estimate, assumption and unresolved risk. Missing data stays visible.
2. For saved research, [connect your ValuEdge account](https://valuedge.app/connect) through Claude. A free account is available. Tool permissions, coverage and usage limits vary. Check the current terms before choosing a [ValuEdge plan](https://valuedge.app/pricing).
3. Ask to save a selected idea if you want to track it. Review the exact destination and confirm before a write. Keep a short note of the thesis, the disconfirming evidence and the next reporting date. Bring that note back for an update.
4. If a request reaches a plan limit, keep the partial results and resume with the same filters after a reset or an eligible upgrade. A wider search never justifies bypassing an allowance.

## What each connection does

All connections use the ValuEdge HTTPS service. The same operation can be present on multiple connections. Only the applicable connection and current tool schema are needed for a given lookup. The catalog and the permissions in your session determine availability.

| Connection | Research task | Service path |
| --- | --- | --- |
| ValuEdge - Stock Research & Portfolio Analysis | Equity research, stock valuation, portfolios, alerts and watchlists | `/mcp` |
| Financial Data by ValuEdge | Company financial statements, comparisons, quotes, price history and plan usage | `/mcp/financial-data` |
| Trading Assistant by ValuEdge | Stock scanner, breakout and pullback setups, candidate saves and risk scenarios | `/mcp/trading-assistant` |
| Dividend Tracker & Data by ValuEdge | Dividend safety, dividend screener, income, calendars and receipts | `/mcp/dividends` |
| Day Trading Journal by ValuEdge | Day trading journal, historical results and hypothetical sizing | `/mcp/day-trading` |
| Investing Research by ValuEdge | Investing research, fair value and margin of safety | `/mcp/value-investing` |
| Trading Journal & Backtesting by ValuEdge | Trading performance, journal entries, strategy discovery and backtesting | `/mcp/trading` |
| Stock Screener - ValuEdge | Stock screening by market, financial conditions and technical filters | `/mcp/screener` |
| Congress & Insider Stock Tracker by ValuEdge | Insider filings, congressional disclosures and ownership | `/mcp/ownership` |
| Stock Market News & Data | Stock market data, news, market movers, dated prices and catalysts | `/mcp/market-data` |
| Broker Sync by ValuEdge | Brokerage linking, synchronized holdings, activity and exposure | `/mcp/broker-sync` |
| Quant Stock Research | Quantitative screening and peer comparisons | `/mcp/quant` |
| Technical Analysis by ValuEdge | Technical analysis of a resolved listing | `/mcp/technical-analysis` |
| Stock Analysis - ValuEdge | Stock analysis, business fundamentals and valuation comparisons | `/mcp/stock-analysis` |
| Portfolio Tracker by ValuEdge | Portfolio analysis and manual tracker records | `/mcp/portfolio` |
| Stock Watchlist Tracker - ValuEdge | Watchlists, folders and ticker changes | `/mcp/watchlist` |

## Claude Code installation

For the ValuEdge release branch, use the following command in a Claude Code version that supports marketplace installation in one step. If you already installed the plugin through Claude, keep that installation.

```text
/plugin install valuedge-investing --marketplace valuedge-app/valuedge-mcp#release/claude-investing
```

## Data, controls and limits

- The plugin can perform local calculations from supplied numbers. The exercises use transparent formulas, worked examples and Markdown worksheets. No local program or package installation is needed for these calculations.
- A requested lookup sends the fields needed for that task to ValuEdge, such as the ticker, filters, dates or selected portfolio. Authorized account reads can return private holdings, journal history or plan usage. Keep credentials in the approved connection flow. This package has no install scripts, shell commands in skills, background tasks or external instruction loaders.
- For a statement or a trade import check, type only the numbers you want to reconcile. The skills do not read attachments, extract chat history, transmit import rows or open a support ticket. Use hypothetical figures for a private exercise.
- Ordinary stock research and portfolio checkups are read-only. For account actions ask separately, review the exact destination, fields, consequences and any known usage cost, then confirm. The account must allow the operation. Changes can persist in ValuEdge. If the service does not confirm a result, check its state before another attempt.

| Requested action | Data sent to ValuEdge and possible effect |
| --- | --- |
| Manage a watchlist | `create_my_watchlist` and `rename_my_watchlist` use the chosen list name and applicable ID. `add_to_my_watchlist` and `remove_from_my_watchlist` can add or remove the selected security. |
| Update a manual tracker | `record_my_portfolio_transaction` and `edit_my_portfolio_transaction` store the selected record fields. `remove_my_portfolio_transaction` and `remove_my_portfolio_holding` can delete the selected record or holding. A supported journal action on `edit_my_portfolio_transaction` saves the approved note or plan. |
| Save a scan result | `save_trading_candidate` stores a selected candidate and its confirmed details. |
| Link a brokerage | `connect_brokerage` begins the selected provider’s connection flow. Review permissions there before authorizing synchronization. |
| Study a strategy | `preview_backtest` checks the proposed rules. `run_backtest` can consume allowance and store the confirmed simulation. `discover_trading_strategies` can compute and cache a requested study using a symbol, period and criteria. |

## Interpreting results

- Dates, coverage and price adjustments matter. Data can be delayed, daily, cached, incomplete or unavailable. Fair value is a model estimate. Backtests depend on timing, sample size, fees and assumptions. Past performance does not guarantee future results.
- Research and education only. You make investment decisions. The plugin cannot place orders, move funds or change subscriptions.

[Setup](https://valuedge.app/connect) · [Terms](https://valuedge.app/terms) · [Privacy](https://valuedge.app/privacy) · [Support](https://valuedge.app/contact)
