# Campaign method

1. **Scrape.** Custom scrapers pulled the attendee list from the event app.
2. **Prepare.** The list was cleaned into prospects with LinkedIn profiles. `analysis/prepare_outreach_list.py` shows this step on fictional rows: it normalizes profile URLs, drops rows without a profile and removes duplicates.
3. **Reach out.** LinkedIn connection requests were sent to attendees around the event with HeyReach. 433 requests, 259 accepted.
4. **Close.** Conversations and deals were tracked in Attio. Two conversations became clients.

## Funnel

| Stage | Count |
| --- | --- |
| Founders at the event (organiser's count) | 10,000+ |
| Connection requests sent | 433 |
| Requests accepted | 259 (59.8%) |
| Clients closed | 2 |
