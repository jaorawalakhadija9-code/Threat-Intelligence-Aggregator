## Threat Intelligence Aggregator

## Project Overview

Threat Intelligence Aggregator is an educational cybersecurity project developed to demonstrate how threat intelligence data can be collected, processed, and analyzed in an automated manner. The project focuses on aggregating Indicators of Compromise (IOCs) such as malicious IP addresses, domains, and URLs from multiple sources and correlating them to identify repeated or high-risk indicators.

This project is strictly designed for defensive cybersecurity learning purposes. It does not perform scanning, exploitation, or attacks. All operations are read-only and based on simulated or static threat intelligence data.

---

## Problem Statement

In real-world cybersecurity operations, threat intelligence data is distributed across multiple feeds and sources in different formats. Security analysts face challenges such as:
Duplicate indicators across multiple feeds
Inconsistent data formats
Manual correlation of threat data
Difficulty in identifying repeated or high-risk indicators
Time-consuming analysis processes
Without proper aggregation and correlation, valuable threat intelligence insights may be missed. This project addresses these challenges through automation.

---

## Project Objectives

The key objectives of this project are:
To automate the aggregation of threat intelligence feeds
To parse Indicators of Compromise (IOCs) safely
To normalize and remove duplicate indicators
To correlate repeated indicators across multiple feeds
To generate actionable blocklists and reports
To follow ethical and legal cybersecurity practices

---

## Project Architecture

The Threat Intelligence Aggregator follows a modular architecture, where each module performs a specific role in the threat intelligence lifecycle.

High-level flow:

User → main.py → Feed Loader → IOC Processing → Correlation Engine → Output Generator → Final Report

Each module operates independently and passes structured data to the next stage, ensuring clean separation of responsibilities.

---

## Modules Implemented

Main Controller (main.py)
Orchestrates the execution of all modules.
Feed Loader Module
Loads threat intelligence data from multiple static feeds.
IOC Parser Module
Extracts Indicators of Compromise such as IP addresses and domains.
Normalization Module
Removes duplicates and standardizes IOC formats.
Correlation Engine
Identifies indicators appearing across multiple feeds and counts occurrences.
Blocklist Generator
Generates IP and domain blocklists for defensive use.
Report Generator
Produces a structured threat intelligence summary report.

---

## Technologies Used

Programming Language: Python
Operating System: Kali Linux
IDE: VS Code / PyCharm
Libraries Used:
os
re
json
csv
collections

---

## Execution Environment

The project was executed on Kali Linux, ensuring compatibility with Linux-based cybersecurity environments. Linux provides native UTF-8 encoding support, allowing seamless processing of threat intelligence data without modification.

All operations were performed in a controlled and ethical environment.

---

## How to Run the Project

Navigate to the project directory and execute:
python3 main.py
Ensure all module files are present in the same directory structure before execution.

---

## Output

The project generates the following outputs:
Threat Intelligence Report
A text-based report summarizing correlated indicators and findings.
IP Blocklist
A list of malicious IP addresses identified across feeds.
Domain Blocklist
A list of malicious domains extracted from threat data.
All outputs are informational and intended for defensive analysis only.

---

## Ethical Notice

This project does NOT perform network scanning, exploitation, or malicious activity. It strictly processes threat intelligence data in a read-only manner and is intended solely for educational and defensive cybersecurity purposes.

---

## Learning Outcomes

Through this project, the following skills and concepts were developed:
Understanding threat intelligence aggregation workflows
IOC parsing and normalization techniques
Correlation-based threat analysis
Python modular programming
Ethical cybersecurity practices

---

## Conclusion

The Threat Intelligence Aggregator project demonstrates how automated aggregation and correlation of threat intelligence can assist security professionals in identifying high-risk indicators efficiently. It provides a strong foundation for understanding defensive threat intelligence operations used in modern cybersecurity environments.

---

## Author

Name: Khadija Qasim Jaorawala
Internship Domain: Cybersecurity