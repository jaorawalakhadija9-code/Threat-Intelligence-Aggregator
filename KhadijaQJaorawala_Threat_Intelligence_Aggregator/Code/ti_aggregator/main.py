from feed_loader import load_feeds
from parser import parse_iocs
from normalizer import normalize_iocs
from correlator import correlate_iocs
from blocklist_generator import generate_blocklists
from report_generator import generate_report

def main():
    print("[+] Threat Intelligence Aggregator Started")

    feeds = load_feeds()
    parsed_iocs = parse_iocs(feeds)
    normalized_iocs = normalize_iocs(parsed_iocs)
    correlated = correlate_iocs(normalized_iocs)

    generate_blocklists(correlated)
    generate_report(correlated)

    print("[+] Aggregation completed successfully")

if __name__ == "__main__":
    main()
