# Conference GTM Outreach: Events to Clients

A founder festival came to Athens with more than 10,000 founders by the organiser's count. Instead of hoping to meet the right people in the crowd, I built a scraper for the attendee list and ran LinkedIn outreach around the event.

**Live case study and funnel:** https://sotirisgianniris.com/portfolio/event-campaign/

| founders at the event | connection requests | accepted | acceptance rate | clients closed |
| --- | --- | --- | --- | --- |
| 10,000+ | 433 | 259 | 59.8% | 2 |

The event and the clients are not named. The two clients were one healthtech company and one cybersecurity company.

## Why it worked

- **A shared context.** A shared event gives both sides a reason to connect, which is why 59.8% of requests were accepted.
- **The list already existed.** The attendee app already held who was coming. Scraping it turned a crowd into a list I could work through.
- **Timing.** Requests went out around the event, while it was still relevant.

## Architecture

```mermaid
flowchart LR
  E[Event attendee app] -->|custom scraper| L[(attendee list)]
  L --> C[analysis/prepare_outreach_list.py<br/>normalize profile URLs,<br/>drop blanks and duplicates]
  C --> O[(outreach list)]
  O --> H[HeyReach<br/>LinkedIn connection requests<br/>around the event]
  H --> A[(accepted: 259 of 433)]
  A --> T[Attio CRM<br/>conversations and deals]
  T --> W[(clients closed: 2)]
```

## Repository layout

```
analysis/
  funnel_metrics.py            acceptance and conversion rates from the published stage counts
  prepare_outreach_list.py     reference list-cleaning step (see note below)
data/
  funnel.csv                   published stage counts
  sample/attendee-export-sample.csv   fictional attendee rows
demo/                          the public case study and interactive funnel
docs/method.md                 the campaign method, step by step
tests/test_analysis.py         offline checks
```

## Run it

Everything uses the Python standard library (3.10+).

```sh
python3 analysis/funnel_metrics.py
python3 analysis/prepare_outreach_list.py data/sample/attendee-export-sample.csv -o output/outreach-list.csv
python3 -m http.server 8000 --directory demo
python3 -m unittest discover -s tests -v
```

## Data and privacy

- No attendee names, profile URLs, event name or client names are included.
- `data/sample/` is fictional.
- `data/funnel.csv` contains only the aggregate counts published on the portfolio page.

## Note on the code

The original attendee-app scraper was not found in the repositories I could inspect, so it is not included. `prepare_outreach_list.py` is a clearly labelled reference implementation of the list-cleaning step, not the original scraper. The HeyReach sequences and Attio pipeline configuration are also not included.
