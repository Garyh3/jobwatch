from utils import normalize_title, is_remote, has_keyword, count_by_company

def test_normalize_title():
    assert normalize_title("  Junior   Data Analyst ") == "Junior Data Analyst"

def test_is_remote():
    assert is_remote("rEmOtE") is True
    assert is_remote("hYbRid") is False
    assert is_remote("Remote - Canada") is True

def test_has_keyword():
    # a match where the title and keyword use different capitals
    assert has_keyword("engineer", ["Engineer"]) is True
    # a match on the SECOND keyword in the list
    assert has_keyword("Designer", ["illustrator", "designer"]) is True
    # no keyword matches
    assert has_keyword("rust", ["assembly"]) is False

def test_count_by_company():
    postings = [
        {"company": "Google", "title": "product manager"},
        {"company": "Google", "title": "junior developer"},
        {"company": "Amazon", "title": "operations"},
        {"company": "Apple", "title": "software developer"}
        # three postings, two from one company and one from another
        # shape: {"company": "...", "title": "..."}
    ]
    assert count_by_company(postings) == {
        "Google": 2,
        "Amazon": 1,
        "Apple": 1
    }