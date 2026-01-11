def generate_report(correlated_iocs):
    print("[+] Generating report")

    with open("final_report.txt", "w") as report:
        report.write("Threat Intelligence Aggregator Report\n")
        report.write("====================================\n\n")

        for ioc, count in correlated_iocs.items():
            report.write(f"{ioc} → Seen {count} times\n")
