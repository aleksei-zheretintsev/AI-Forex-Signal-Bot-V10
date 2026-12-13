# AI Forex Signal Bot V10 · R4.20

[Русский](README.ru.md) · [Video · 56 s](video/demo_r420.mp4) · [14 screenshots](docs/GALLERY.md) · [Engineering case study](docs/CASE_STUDY.md)

A Telegram Mini App for tracking virtual observations across FOREX and OTC. The engineering challenge is keeping each instrument and expiry independent, even when several observations start in the same second.

> Development is paused. The offline demo uses synthetic data and sends no orders. The AI index is a technical indicator. It does not estimate the probability of success. Virtual outcomes do not establish profitability.

| Home | TIME · Radar | Direction · F138A |
|---|---|---|
| ![Home](screenshots/01_home_r420.png) | ![Radar](screenshots/04_time_engine_ready.png) | ![F138A](screenshots/05_direction_engine_ready.png) |

## Try it offline

Download the repository and open [demo/index.html](demo/index.html) locally. Start two observations with different expiries. Advance the clock by one minute and compare their states in the journal. The browser simulates outcomes independently of the Python example.

Run from the repository root with Python 3.12, using only the standard library.

```bash
python -m unittest discover -s tests -v
python demo/observation.py
```

Expected output is WIN for PAIR-A and LOSS for PAIR-B. The [tests](tests/test_observation.py) cover isolation, invalid quotes, timing boundaries and final states.

## Inside the private R4.20 prototype

```mermaid
flowchart TD
  UI["Telegram Mini App"] --> API["Python · owner access check"]
  Feed["REST API + streaming quotes"] --> M["FOREX / OTC · UTC"]
  M --> T["TIME Engine · Radar"]
  M --> D["Direction Engine · F138A"]
  API --> T
  API --> D
  API --> A["Academy"]
  T --> H["Radar journal"]
  D --> J["Direction journal"]
  H --> S["Historical statistics"]
  J --> S
  S --> UI
```

- **TIME Engine** searches for entry conditions. **Direction Engine** returns a direction or WAIT. Each mode keeps its own history.
- **2 markets × 10 pairs × 4 expiries** (1, 2, 3 or 5 minutes) give up to 80 market–pair–expiry configurations. Times are stored in UTC and displayed locally.
- **Academy** contains 28 modules, 119 lessons and 95 illustrations. The gallery shows the interface.

The public files illustrate the workflow. Production engines, data feeds, databases, deployment settings and course materials remain private.
