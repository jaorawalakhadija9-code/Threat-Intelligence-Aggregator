from collections import Counter

def correlate_iocs(iocs):
    print("[+] Correlating IOCs")
    counts = Counter(iocs)
    return {ioc: count for ioc, count in counts.items() if count >= 1}
