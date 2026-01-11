def load_feeds():
    print("[+] Loading threat intelligence feeds")

    # Simulated feeds (no real internet use)
    return {
        "feed1": [
            "185.220.101.45",
            "malicious-domain.com",
            "e99a18c428cb38d5f260853678922e03"
        ],
        "feed2": [
            "185.220.101.45",
            "bad-site.net",
            "malicious-domain.com"
        ]
    }
