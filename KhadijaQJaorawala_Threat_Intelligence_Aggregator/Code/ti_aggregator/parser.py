def parse_iocs(feeds):
    print("[+] Parsing IOCs from feeds")
    parsed = []

    for feed in feeds.values():
        for ioc in feed:
            parsed.append(ioc)

    return parsed
