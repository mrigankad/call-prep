# Source log

Every factual line in a call prep brief points to a source logged in the Sources section. This file says how to find, rank, date and record them.

## Where to look, in order

1. **The company's own pages.** About, product, leadership (if public), press or news room, careers. Good for what they say about themselves. Weak for numbers, which may be marketing.
2. **Regulatory and filing sources.** Annual reports, stock exchange filings, company registry records, public tender results. Strong for size, revenue, locations and dates.
3. **Press releases and trade press.** Good for dated events. Check whether a release is the company's own (it is then a claim by the company) or an independent report.
4. **Reputable news.** Good for events and quotes. Check the date of the event, not the date of the article.
5. **Job postings.** Useful for inferred priorities (a hiring page for route planners suggests a route focus). Always label the inference.
6. **Customer or partner pages.** Useful for who they work with. Treat as their claim about the partner.

Weak sources to avoid as the only support: unsourced aggregator sites, forum posts, AI-generated summaries of a company, pages with no date and no author.

## Recording a source

Each entry in the Sources section has one line:

```markdown
[S1] Company annual report 2025, Example Holdings, 2026-03, https://example.com/annual-2025
[S2] "Second warehouse opens in the south", Trade Monthly, 2026-10-14, https://example.com/news/warehouse
[S3] Careers page, route planner role, Example Holdings, 2026-11, https://example.com/careers
```

Each line has a marker, a title, a publisher or owner, a date and a URL. The checker warns on a source with no URL and no date.

Use the date the source was published or the date you opened it, and say which. If the source has no date, write "undated" and do not use it for news.

## Dating news

| Format in the brief | Use when |
|---|---|
| `2026-10-14` | The day is known |
| `2026-10` | Only the month is known |
| `October 2026` | Month name in the source |

Event date beats article date. "Opened in September" reported in October is `2026-09`.

## The twelve-month rule

Today minus twelve months is the cut-off. News before it is flagged. Keep flagged news only when it still explains a current priority, and say so in the line. The checker takes `--today` so the cut-off can be tested against a fixed date.

## Reporting gaps

If a section has no usable source, say so in one line: "No news found in the last 12 months in sources opened on the date above." A visible gap tells the caller what to ask, and it stops the brief from filling with guesses.

## Before the call

- Open each source at least once in the week before the call. Pages change.
- Re-check any number you plan to quote.
- If a source has been taken down, remove the claim or replace it with a current source.
