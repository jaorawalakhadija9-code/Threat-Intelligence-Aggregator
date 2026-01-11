def generate_blocklists(correlated_iocs):
    print("[+] Generating blocklists")

    with open("ip_blocklist.txt", "w") as f:
        for ioc in correlated_iocs:
            if ioc.replace(".", "").isdigit():
                f.write(ioc + "\n")
