"""Report discrepancies between publication inventory and research, without writes."""
import argparse
import json
from pathlib import Path


def _by_date(rows, ledger):
    result = {}
    for row in rows:
        day = row["date"]
        if day in result:
            raise ValueError(f"Duplicate {ledger} date: {day}")
        result[day] = row
    return result


def compare(publication, research):
    """Return only discrepant dates; agreement is not proof of completed research."""
    inventory = _by_date(publication, "publication")
    evidence = _by_date(research, "research")
    discrepancies = []
    for day in sorted(inventory.keys() | evidence.keys()):
        published, researched = inventory.get(day), evidence.get(day)
        published_count = published["verifiedArticles"] if published else None
        research_count = researched["verifiedArticles"] if researched else None
        published_status = published["status"] if published else None
        research_status = researched["archiveStatus"] if researched else None
        issues = []
        if published is None:
            issues.append("missing_publication")
        elif researched is None:
            issues.append("missing_research")
        else:
            if published_count != research_count:
                issues.append("count_mismatch")
            if published_status != research_status:
                issues.append("status_mismatch")
        if issues:
            discrepancies.append({
                "date": day, "issues": issues,
                "published_count": published_count, "research_count": research_count,
                "published_status": published_status, "research_status": research_status,
            })
    return discrepancies


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[1]
    parser.add_argument("--publication", type=Path, default=root / "docs/history-coverage.json")
    parser.add_argument("--research", type=Path, default=root / "research/coverage-audit.json")
    args = parser.parse_args()
    publication = json.loads(args.publication.read_text(encoding="utf-8"))
    research = json.loads(args.research.read_text(encoding="utf-8"))["days"]
    print(json.dumps(compare(publication, research), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
