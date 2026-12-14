<div align="center">

# AI Forex Signal Bot V10 · R4.20

### Python market-research platform and Telegram Mini App for FOREX and OTC analysis

[![Portfolio tests](https://github.com/aleksei-zheretintsev/AI-Forex-Signal-Bot-V10/actions/workflows/tests.yml/badge.svg)](https://github.com/aleksei-zheretintsev/AI-Forex-Signal-Bot-V10/actions/workflows/tests.yml)
![Release](https://img.shields.io/badge/release-R4.20-c9a24a)
![Status](https://img.shields.io/badge/status-paused%20%C2%B7%20portfolio-6b7280)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Telegram Mini App](https://img.shields.io/badge/Telegram-Mini%20App-26A5E4?logo=telegram&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-HTML%2FCSS-F7DF1E?logo=javascript&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-journals-003B57?logo=sqlite&logoColor=white)
![MetaTrader 5](https://img.shields.io/badge/MetaTrader%205-FOREX%20data-4a5568)

**English** · [Русский](README_RU.md) · [Demo video · 56 s](video/demo_r420.mp4) · [Gallery · 14 screenshots](docs/GALLERY.md) · [Engineering case study](docs/CASE_STUDY.md)

</div>

**AI Forex Signal Bot V10** is a research-oriented software platform for automated FOREX and OTC market analysis, detection of potential entry conditions, directional assessment, virtual observation statistics and technical-analysis education.

The project combines algorithmic market analysis, quote ingestion and processing, two independent analytical engines, local databases, automated research workflows and a Telegram Mini App interface.

> [!IMPORTANT]
> The closed R4.20 prototype is **paused**. The public offline demo uses fictional data and never submits orders. The technical score is **not** a probability of success. Virtual observation outcomes do not establish profitability.

| Home | TIME Engine · Radar | Direction Engine · F138A |
| :---: | :---: | :---: |
| <img src="screenshots/01_home_r420.png" width="250" alt="Home screen"> | <img src="screenshots/08_parallel_observations.png" width="250" alt="Parallel radar observations"> | <img src="screenshots/11_direction_buy_demo.png" width="250" alt="Direction Engine result"> |
| Market selection, statistics and academy | Up to 40 independent observations per market | BUY / SELL / WAIT with a technical score |

## Contents

- [Platform capabilities](#platform-capabilities)
- [1. TIME Engine — entry-condition detection](#1-time-engine--entry-condition-detection)
- [2. Direction Engine — AI directional assessment](#2-direction-engine--ai-directional-assessment)
- [3. Market radar and parallel observations](#3-market-radar-and-parallel-observations)
- [4. Historical statistics and analytics](#4-historical-statistics-and-analytics)
- [5. AI SIGNAL BOT Academy](#5-ai-signal-bot-academy)
- [6. Market data ingestion and processing](#6-market-data-ingestion-and-processing)
- [7. Research infrastructure](#7-research-infrastructure)
- [8. User interface](#8-user-interface)
- [9. Technology stack](#9-technology-stack)
- [10. System architecture](#10-system-architecture)
- [11. Testing and security](#11-testing-and-security)
- [12. Demonstration materials](#12-demonstration-materials)
- [13. Professional skills demonstrated](#13-professional-skills-demonstrated)
- [14. Current status and public scope](#14-current-status-and-public-scope)
- [Author · Usage terms · Disclaimer](#project-author)

## Platform capabilities

| Component | Closed R4.20 prototype |
| --- | --- |
| FOREX | 10 currency pairs |
| OTC | 10 currency pairs |
| Expiries | 1, 2, 3 and 5 minutes |
| Analytical engines | Two independent modes: TIME Engine (radar) and Direction Engine (F138A) |
| Parallel observations | Up to 40 per market, 80 in total (2 markets × 10 pairs × 4 expiries) |
| Statistics | Separate histories for radar observations and AI assessments |
| Academy | 28 modules · 119 lessons · 95 illustrations |
| Interface | Telegram Mini App (vanilla JavaScript, HTML/CSS) |
| Automation | Quote ingestion, research batches, self-tests and logging |

## 1. TIME Engine — entry-condition detection

The TIME Engine watches the market for the moment when the conditions of an analytical rule are met. The research part of the project explored horizontal support and resistance, sloped trendlines, price channels and channel-boundary reactions, breakouts and retests, trend continuation and pullbacks, candlestick combinations, technical indicators, elements of Smart Money Concepts and multi-timeframe combinations.

Research strategies were evaluated separately from the demonstration mode, and not every researched rule was implemented in the interface or validated. In R4.20 the radar runs a demonstration rule (*DEMO · breakout / levels / retest*) on closed one-minute candles. When the rule fires, the system records a virtual observation with direction, entry reference price, timestamp and selected expiry, then settles it with the quote at expiry.

| Ready to search | Parallel observations | Virtual entry |
| :---: | :---: | :---: |
| <img src="screenshots/04_time_engine_ready.png" width="230" alt="TIME Engine ready"> | <img src="screenshots/08_parallel_observations.png" width="230" alt="Parallel observations"> | <img src="screenshots/09_virtual_entry.png" width="230" alt="Virtual entry"> |

## 2. Direction Engine — AI directional assessment

The independent **F138A** engine evaluates technical characteristics of the current market and returns a demonstration output: **BUY** (upward), **SELL** (downward) or **WAIT** (insufficient conditions). The interface shows the technical score, entry reference price, expiry, countdown and the observation outcome.

The technical score is **not** a statistically calibrated probability, and F138A is **not** a validated machine-learning forecasting model. The Direction Engine runs independently of the TIME Engine and keeps its own history.

| SELL example | BUY example | Completed example |
| :---: | :---: | :---: |
| <img src="screenshots/10_direction_sell_demo.png" width="230" alt="SELL example"> | <img src="screenshots/11_direction_buy_demo.png" width="230" alt="BUY example"> | <img src="screenshots/12_direction_completed_demo.png" width="230" alt="Completed observation"> |

> [!NOTE]
> The 68 % and 79 % values are technical scores of individual virtual observations, not win probabilities. The WIN shown is one interface example, not a statistic. The [offline demo](demo/index.html) shows WIN, LOSS and DRAW outcomes on fictional data.

## 3. Market radar and parallel observations

Two markets × 10 pairs × four expiries give up to 80 independent configurations. The design includes active-observation control, deduplication, per-pair state isolation, independent recording of entry and exit quotes, expiry handling and state recovery after restart. A key engineering challenge was handling simultaneous events correctly — several observations can start in the same second and must settle independently (see the [case study](docs/CASE_STUDY.md)). Synthetic load checks do not establish performance under live market conditions.

## 4. Historical statistics and analytics

The interface provides FOREX and OTC virtual-observation history, results by pair and expiry, active and completed observations, statistics for today, 7 days, 30 days or a custom period, a separate AI-assessment history and individual observation outcomes.

<img src="screenshots/06_statistics_filters.png" width="250" align="right" alt="Statistics filters">

The two engines keep separate histories. The research layer also evaluated algorithms on historical data using observation counts, win rate and modelled ROI. These measures do not demonstrate future profitability; research results — positive and negative — were recorded with equal care.

<br clear="right">

## 5. AI SIGNAL BOT Academy

<img src="screenshots/07_academy.png" width="250" align="right" alt="Academy">

An educational platform built into the Telegram Mini App: **28 thematic modules, 119 lessons and 95 illustrations**. Topics range from market fundamentals, FOREX and OTC, chart reading, Japanese candlesticks and patterns, levels, trends and channels, and technical indicators to elements of SMC, risk management, trading psychology and statistical analysis — including a module on keeping an honest trading journal and one on scam and security awareness.

No separate app is needed. The complete course remains part of the closed prototype; the public repository shows its interface.

<br clear="right">

## 6. Market data ingestion and processing

The closed project's data layer includes external quote sources (**OTCharts API** for OTC, **MetaTrader 5** for FOREX), REST and streaming quote intake, processing of historical and incoming quotes, timeframe aggregation, data-quality checks for gaps and duplicates, automated historical synchronisation, local SQLite/CSV storage and logging.

Timestamps are stored in UTC and converted to the local time zone for display. Scheduled quote downloading is currently **disabled**.

## 7. Research infrastructure

Separate research work included historical backtesting, large-scale comparison of indicator combinations and expiries, market-regime analysis, price-channel geometry, level and breakout studies, **Random Forest and Gradient Boosting experiments**, comparisons across historical periods, frozen prospective protocols and recording of both positive and negative results.

These experiments do not mean that ML methods are deployed in the current Direction Engine, nor that a profitable trading strategy has been found.

## 8. User interface

The Telegram Mini App brings together the home screen, market and pair selection, expiry selection, entry-condition search, AI assessment, active virtual observations, outcome journal, historical statistics, academy, profile and settings. Statistics and education are reachable from the home screen.

| OTC pairs | FOREX pairs | Observation history | Settings |
| :---: | :---: | :---: | :---: |
| <img src="screenshots/02_otc_pairs.png" width="190" alt="OTC pairs"> | <img src="screenshots/03_forex_pairs.png" width="190" alt="FOREX pairs"> | <img src="screenshots/14_observation_history.png" width="190" alt="History"> | <img src="screenshots/13_settings.png" width="190" alt="Settings"> |

All 14 screenshots with captions: [docs/GALLERY.md](docs/GALLERY.md).

## 9. Technology stack

| Area | Closed prototype | Public demo |
| --- | --- | --- |
| Language | Python 3.12 (standard-library HTTP server) | Python 3.12, standard library only |
| Interface | Telegram Bot API, Telegram Mini Apps, JavaScript, HTML/CSS | HTML/JavaScript |
| Data | REST APIs, streaming quotes, JSON, CSV, SQLite | Fictional data |
| Market sources | OTCharts API (OTC), MetaTrader 5 (FOREX) | None |
| Operations | Windows Task Scheduler, Tailscale Funnel, Git/GitHub | GitHub Actions |
| Process | Automated tests, self-tests, versioned releases with rollback, AI-assisted development | 13 unit tests |

## 10. System architecture

The modular design separates quote ingestion and validation, historical storage, research modules, the TIME Engine, the Direction Engine, the observation manager, statistics, the academy, the application server and the Telegram Mini App, so analytical logic, data infrastructure and interface can evolve independently.

```mermaid
flowchart LR
  subgraph Client
    U["Telegram user"] --> MA["Telegram Mini App<br/>JS · HTML/CSS"]
  end
  subgraph Server["Python server · owner only"]
    GW["HTTPS gateway<br/>Tailscale Funnel"] --> API["JSON API<br/>Telegram initData check"]
  end
  subgraph Engines
    T["TIME Engine · Radar"]
    D["Direction Engine · F138A"]
    S["Statistics & history"]
    A["Academy 28 / 119 / 95"]
  end
  subgraph Data
    W["Quote workers<br/>OTCharts · MetaTrader 5"] --> Q["Closed M1 candles<br/>UTC · quality checks"]
    J["Journals<br/>JSON · SQLite"]
  end
  MA --> GW
  API --> T & D & S & A
  Q --> T & D
  T --> J
  D --> J
  J --> S
```

Each release (08Q13 → R4 → … → R4.20) wraps the previous server version and extends the interface, with self-tests and a rollback path. Details: [engineering case study](docs/CASE_STUDY.md).

## 11. Testing and security

Development used self-tests and regression tests for pair isolation, time boundaries, invalid quotes, parallel observations, state recovery, deduplication and access control, together with versioning and rollback.

The public repository contains **13 automated tests**, run on every push by GitHub Actions (badge above). They cover observation isolation, separate expiries, WAIT rejection, missing and late evidence, market/pair matching, outcome classification and the timestamp contract (non-finite or invalid times are rejected; 5-second tolerance boundaries; invalid tolerance values are rejected).

### Run the public demo

Open `demo/index.html` locally in a browser. Start two observations with different expiries, advance the simulated clock by one minute and compare their journal states. The browser demo and the Python example are independent and use fictional data.

From the repository root (Python 3.12, standard library only):

```bash
python -m unittest discover -s tests -v
python demo/observation.py
```

The example prints WIN for PAIR-A and LOSS for PAIR-B.

## 12. Demonstration materials

[![Watch the R4.20 demo video](docs/video_cover.png)](video/demo_r420.mp4)

The repository includes 14 screenshots of the real R4.20 interface, a silent 56-second video, an offline demo, reference Python code with tests, an architecture diagram, an engineering case study and bilingual documentation.

Screenshots and video of the closed prototype were captured during a **manual demonstration run by the owner on 13 December 2026**, including incoming OTC quotes. This was not a scheduled job. Individual observations and the WIN outcomes shown are interface examples, not a representative sample or evidence of profitability. The Telegram footer and local time zone are hidden.

## 13. Professional skills demonstrated

AI automation · software architecture · external API integration · workflow automation · data processing and quality control · analytical system development · Telegram Mini App development · algorithm research and testing · concurrent state management · technical documentation · quality assurance · coordination of AI-assisted software development.

## 14. Current status and public scope

Closed prototype R4.20: active development is paused. This public repository is a professional portfolio and a safe educational implementation of selected engineering components. Proprietary trading algorithms, real market databases, credentials, deployment settings and the full course are **not** published. The application never opens real trades automatically.

| Public in this repository | Private (not published) |
| --- | --- |
| Offline demo, reference Python model, 13 tests, CI | Strategy rules and research code |
| 14 screenshots, video, case study, documentation | Quote databases, journals, deployment settings |
| Architecture overview | Credentials, full academy course |

## Project author

**Aleksei Zheretintsev** — AI Automation & Workflow Specialist. AI automation, AI operations, API integrations, Python, Telegram applications, Web3 and analytical systems. [GitHub profile](https://github.com/aleksei-zheretintsev)

## Usage terms

This repository is published for portfolio review and education. No open-source license is granted at this time; the closed R4.20 prototype remains private.

## Disclaimer

For research, demonstration and education only. Not personalised investment advice. Technical scores are not probabilities, and virtual observations do not guarantee returns. Binary options carry the risk of losing the entire amount invested.
