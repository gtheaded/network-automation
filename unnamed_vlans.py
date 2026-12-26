vlans = [
    {"id": 10, "name": "Users"},
    {"id": 20, "name": ""},
    {"id": 30, "name": "Voice"},
    {"id": 40, "name": ""},
]

def unnamed_vlans(vlans):
    result = []
    for vlan in vlans:
        if vlan["name"] == "":
            result.append(vlan["id"])
    return result

print(unnamed_vlans(vlans))
