I used Claude for this. My prompt was minimal: I uploaded the starter zip and asked it to fix the failing tests and build on top of it. Claude read the repo, fixed the bugs and wrote the search function and a Flask endpoint. I did not write the code myself.

What I did: I ran the starter repo and confirmed the 3 failing tests. I then ran the fixed version locally and checked that all 8 tests pass and that /jobs?city=Pune&q=analyst returns the expected result. I hit two small problems along the way: pytest couldn't find the jobfeed module (it worked with python -m pytest), and I got a 404 because I opened / instead of /jobs.

What I did not do: I only did the backend track, not the frontend page. I also did not resolve how duplicates are handled: the same job is sometimes listed twice with different dates or experience requirements, and the code keeps the first one it sees, so a fresher post can be dropped. I know about this limitation but did not fix it.

Total time was about 30 minutes, most of it with AI doing the coding and me running and checking it.