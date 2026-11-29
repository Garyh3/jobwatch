def normalize_title(title):
    return " ".join(title.split())

def is_remote(location):
    return "remote" in location.casefold()

def has_keyword(title, keywords):
    for k in keywords:
        if k.casefold() in title.casefold():
            return True
    return False

def count_by_company(postings):
    my_dict = {} 
    for p in postings:
        company = p.get("company")
        if company not in my_dict:
            my_dict[company] = 0
        my_dict[company]+= 1
    return my_dict