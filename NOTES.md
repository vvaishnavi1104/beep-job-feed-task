Broke: min_years read the LAST number ("0-2" -> 2, "1-3" -> 3), hiding freshers; city aliases and dedupe were case-sensitive.
Changed: min_years takes the first number; normalize_city lowercases before alias lookup; dedupe key is case/whitespace-insensitive and uses the normalized city.
Added: search() in feed.py (city + title filter, newest first) and Flask GET /jobs?city=&q= in app.py; 5 extra tests in tests/test_search.py.
Result: 3 original tests + my 5 pass; 325 posts -> 231 after dedupe -> 164 fresher posts.
Not done / unsure: duplicates often differ in posted_on and experience (54 of 72 groups); I keep the first one seen, not the newest, so a fresher post can be dropped in favour of a senior duplicate.
Not done: the frontend track; no pagination or fuzzy search; q matches title only, not company.
Threw away: deduping on URL, because tracking params make it unreliable.
