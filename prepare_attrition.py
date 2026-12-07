"""Reproduce the headline attrition rates from the bundled employee CSV."""

import argparse
from pathlib import Path

import pandas as pd


SOURCE = Path(__file__).resolve().parent / "Data" / "HR_Analytics.csv"


def prepare_employees():
    employees = pd.read_csv(SOURCE).drop_duplicates()
    manager_tenure = employees.groupby("JobRole")["YearsWithCurrManager"]
    employees["YearsWithCurrManager"] = employees["YearsWithCurrManager"].fillna(
        manager_tenure.transform("median")
    )
    employees = employees.drop(columns=["EmployeeCount", "Over18", "StandardHours"])
    employees["BusinessTravel"] = employees["BusinessTravel"].replace(
        {"TravelRarely": "Travel_Rarely"}
    )
    return employees.sort_values(
        "YearsWithCurrManager", ascending=False, kind="stable"
    ).drop_duplicates(subset="EmpID")


def print_rate(label, employees):
    attritions = employees["Attrition"].eq("Yes").sum()
    print(f"{label}: {attritions:,}/{len(employees):,} ({attritions / len(employees):.2%})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the cleaned data to a new CSV")
    args = parser.parse_args()

    employees = prepare_employees()
    if args.output is not None:
        try:
            with args.output.open("x", encoding="utf-8", newline="") as output:
                employees.to_csv(output, index=False)
        except OSError as error:
            parser.error(str(error))

    print_rate("Overall", employees)
    print_rate("Overtime", employees[employees["OverTime"].eq("Yes")])
    print_rate("No overtime", employees[employees["OverTime"].eq("No")])


if __name__ == "__main__":
    main()
