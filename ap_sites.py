aps = [
    {"name": "AP-01", "site": "Cordoba"},
    {"name": "AP-02"},
    {"name": "AP-03", "site": "Rosario"},
]

for ap in aps:
    print(ap["name"], ap.get("site", "no site"))
