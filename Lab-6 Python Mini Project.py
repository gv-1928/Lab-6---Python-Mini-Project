records = []
efficiency = 0.80
days_in_month = 30
def calc_daily(cap_kw, sun_hrs):
    return round(cap_kw * sun_hrs * efficiency, 2)
def calc_monthly(daily_kwh):
    return round(daily_kwh * days_in_month, 2)
def format_table(headers, rows):
    widths = [
        max([len(header)] + [len(row[index]) for row in rows])
        for index, header in enumerate(headers)
    ]
    border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"
    def format_row(row):
        return "|" + "|".join(
            " " + value.ljust(widths[index]) + " "
            for index, value in enumerate(row)
        ) + "|"
    lines = [border, format_row(headers), border]
    lines.extend(format_row(row) for row in rows)
    lines.append(border)
    return "\n".join(lines)
def create_report():
    headers = [
        "No.",
        "Day / Note",
        "Capacity (kW)",
        "Sunlight (hrs)",
        "Daily (kWh)",
        "Monthly (kWh)",
    ]
    rows = []
    for index, record in enumerate(records, start=1):
        rows.append([
            str(index),
            str(record[0]).replace("|", "/"),
            f"{record[1]:.2f}",
            f"{record[2]:.2f}",
            f"{record[3]:.2f}",
            f"{record[4]:.2f}",
        ])

    daily_values = [record[3] for record in records]
    summary_rows = [
        ["Highest", f"{max(daily_values):.2f}"],
        ["Lowest", f"{min(daily_values):.2f}"],
        ["Average", f"{sum(daily_values) / len(daily_values):.2f}"],
        ["Difference", f"{max(daily_values) - min(daily_values):.2f}"],
    ]
    title = "SOLAR ENERGY GENERATION REPORT"
    report_lines = [
        title,
        "=" * len(title),
        "",
        "ASSUMPTIONS",
        "System efficiency: 80%",
        "Month length: 30 days",
        "",
        "SAVED CALCULATIONS",
        format_table(headers, rows),
        "",
        "DAILY GENERATION SUMMARY (kWh)",
        format_table(["Metric", "Value"], summary_rows),
        "",
    ]
    return "\n".join(report_lines)
def write_report():
    with open("solar_report.txt", "w", encoding="utf-8") as report_file:
        report_file.write(create_report())
def save_record(label, capacity_kw, sun_hours, daily_kwh, monthly_kwh):
    records.append([label, capacity_kw, sun_hours, daily_kwh, monthly_kwh])
    write_report()
    print("Saved! Report written to solar_report.txt.")
def compare_records():
    if not records:
        print("No records saved yet.")
        return
    write_report()
    print()
    print(create_report())
    print("\nReport updated: solar_report.txt")
def main_app():
    while True:
        print("\n1. Calculate & Save  |  2. Compare Records  |  3. Exit")
        choice = input("Choose (1/2/3): ")
        if choice == "1":
            label = input("Day / Note (e.g., Monday): ")
            capacity_kw = float(input("Panel capacity (in kW): "))
            sun_hours = float(input("Average sunlight hours: "))
            daily_kwh = calc_daily(capacity_kw, sun_hours)
            monthly_kwh = calc_monthly(daily_kwh)
            print(f"-> Daily Generation: {daily_kwh} kWh")
            print(f"-> Monthly Generation: {monthly_kwh} kWh")
            if input("Save record? (y/n): ").lower() == "y":
                save_record(label, capacity_kw, sun_hours, daily_kwh, monthly_kwh)
        elif choice == "2":
            compare_records()
        elif choice == "3":
            break
main_app()


