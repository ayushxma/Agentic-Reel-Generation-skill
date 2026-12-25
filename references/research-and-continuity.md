# Research, Fact-Checking & Series Continuity

## Research report
For mythology, history, science, psychology, current affairs or other factual subjects,
create `reports/research_report.json` before scripting. Use reputable primary sources
where practical and corroborate important claims with independent sources.

Suggested structure:
```json
{
  "topic": "Topic",
  "claims": [
    {
      "claim": "Claim used in the script",
      "classification": "scripture|historical_evidence|folklore|interpretation|scientific_fact",
      "sources": [
        {"title": "Source title", "url": "https://example.org", "publisher": "Publisher"}
      ],
      "confidence": "high|medium|low",
      "caveat": "What the source does not establish"
    }
  ],
  "review_notes": []
}
```

Rules:
- Do not invent citations, quotations, chapter numbers, dates or source passages.
- Distinguish a text's own narrative from independent historical evidence.
- Label oral traditions and regional retellings as folklore or lok-katha.
- If sources disagree, explain the disagreement instead of silently choosing one.
- For educational topics, avoid overstating correlation as causation.
- If the evidence is weak, revise the script or clearly qualify the claim.

## Series bible
`memory/series/<series_id>/series_bible.json` is a continuity aid, not a source of truth about real history.
Load only the selected series bible. Standalone reels load no bible. Update it only after the user approves the series direction. Keep entries concise and
record what is established versus merely planned.

Fields:
- `series_id`, `title`, `genre`, `language`, `premise`
- `canon.characters`: name, role, visual_profile, voice_profile, established_facts
- `canon.locations`: name, visual_profile, established_facts
- `timeline`: episode_id, date_in_story, events
- `open_threads`: clue, introduced_in, status
- `episode_summaries`: episode_id, approved_summary, ending_hook
- `planned`: clearly marked non-canon ideas

Never silently rewrite established canon. If a new script conflicts, flag the conflict and
ask whether the user wants a deliberate retcon.

## Originality and archive comparison
Compare concepts across more than titles: premise, setting, protagonist role, central prop,
conflict, reveal mechanism, hook wording and ending image. Similarity is a warning for
human/agent review, not proof of copying. Do not claim a mathematical originality guarantee.
