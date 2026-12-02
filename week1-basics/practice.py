import csv
from datetime import datetime

DATE_FORMAT = "%Y-%m-%d %H:%M"


def downtime_minutes(start, end):
    start_dt = datetime.strptime(start, DATE_FORMAT)
    end_dt = datetime.strptime(end, DATE_FORMAT)
    return (end_dt - start_dt).total_seconds() / 60


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def total_by(rows, column):
    totals = {}
    for row in rows:
        key = row[column]
        minutes = downtime_minutes(row["start_time"], row["end_time"])
        totals[key] = totals.get(key, 0) + minutes
    return totals


def print_ranked(title, totals):
    """Cetak jumlah, daripada paling besar ke paling kecil."""
    print(title)
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    for name, total in ranked:
        print(f"  {name}: {total:.0f} minute")
    print()


rows = read_rows("downtime_log.csv")

print_ranked("Downtime by machine:", total_by(rows, "machine"))
print_ranked("Downtime by reason:", total_by(rows, "reason"))
