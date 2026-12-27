aps = [
    {"name": "AP-01", "site": "Cordoba", "clients": 12},
    {"name": "AP-02", "site": "Rosario", "clients": 45},
    {"name": "AP-03", "site": "Cordoba", "clients": 38},
]

def clients_by_site(aps):
    result = {}
    for ap in aps:
        result[ap["site"]] = result.get(ap["site"],0)+ap["clients"]

    return result
print(clients_by_site(aps))



