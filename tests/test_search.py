from jobfeed.feed import search, load

JOBS = load()

def test_search_city_is_case_and_alias_insensitive():
    assert search(JOBS, city="bangalore") == search(JOBS, city="Bengaluru")
    assert all(j["city"] == "Pune" for j in search(JOBS, city="PUNE"))

def test_search_role_contains_ignores_case():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)

def test_search_newest_first():
    dates = [j["posted_on"] for j in search(JOBS)]
    assert dates == sorted(dates, reverse=True)

def test_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))
    assert all(j["experience"] for j in search(JOBS))

def test_http_endpoint():
    import app
    r = app.app.test_client().get("/jobs?city=Pune&q=analyst")
    assert r.status_code == 200 and r.json == search(JOBS, "Pune", "analyst")
