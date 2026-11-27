<div align="center">

![Header](https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0f766e&height=170&section=header&text=Coverage%20XML%20Summary&fontSize=34&fontColor=ffffff&animation=twinkling)

[![Typing](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=19&pause=1000&color=14B8A6&center=true&vCenter=true&width=650&lines=Small+tool%2C+clear+insight;Local-first+%E2%80%A2+Beginner-friendly)](https://git.io/typing-svg)

![License](https://img.shields.io/github/license/CyberLoop-dev/python-coverage-xml-summary)
![Language](https://img.shields.io/github/languages/top/CyberLoop-dev/python-coverage-xml-summary)
![Stars](https://img.shields.io/github/stars/CyberLoop-dev/python-coverage-xml-summary)
![Last commit](https://img.shields.io/github/last-commit/CyberLoop-dev/python-coverage-xml-summary)

![Project mark](assets/mark.svg)

</div>

## 📖 Overview

A dependency-free CLI for Cobertura-style coverage reports. It summarizes overall and per-file line/branch coverage and can return a non-zero exit code when a configured line-coverage threshold is not met.

## ✨ Features

- 📊 Report overall line and branch coverage percentages
- 📁 Rank files by line coverage
- 🚦 Enforce a configurable line-coverage threshold
- 🧾 Export structured JSON
- 🔒 Read a local XML report only

## 🖥️ Demo

No hosted demo is claimed. Run the project locally using the steps below.

## 🚀 Quick Start

```bash
python -m pip install -e .
coverage-xml-summary coverage.xml
coverage-xml-summary coverage.xml --fail-under 80
```

## 🧰 Tech Stack

Python 3.10+ standard library (`xml.etree.ElementTree`, `argparse`, `json`).

## 🗂️ Folder Structure

```text
python-coverage-xml-summary/
├── coverage_xml_summary.py
├── tests/test_coverage_xml_summary.py
├── assets/mark.svg
├── pyproject.toml
├── .gitignore
├── LICENSE
└── README.md
```

## 🗺️ Roadmap

- [ ] Add more edge-case examples
- [ ] Improve machine-readable output and documentation
- [ ] Expand the automated test fixtures

## 🤝 Contributing

Issues and pull requests are welcome. Keep changes focused, document behavior, and add a regression test for each bug fix.

## 📄 License

Released under the [MIT License](LICENSE).

<div align="center">

![Footer](https://capsule-render.vercel.app/api?type=waving&color=0:0f766e,100:111827&height=110&section=footer&animation=twinkling)

</div>
