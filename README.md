from pathlib import Path

readme = r'''# Solar Energy Calculator

A lightweight Python command-line application that estimates daily and monthly solar energy generation, saves calculation results during the current session, and compares multiple estimates.

## Overview

The Solar Energy Calculator uses a solar panel's rated capacity and the average daily sunlight hours to estimate its energy output. It applies a fixed system-efficiency factor and presents the results in kilowatt-hours (kWh).

The programme also allows you to save calculations temporarily, compare saved results, and generate a text report.

## Features

- Estimate daily solar energy generation.
- Estimate monthly generation using a 30-day month.
- Save multiple calculations during a programme session.
- Compare saved calculations.
- Display the highest, lowest, average, and difference in daily generation.
- Generate a structured `solar_report.txt` file.
- Run using Python's standard library; no third-party packages are required.

## Requirements

| Requirement | Details |
|---|---|
| Python | Python 3 |
| Dependencies | None |
| Operating system | Any system with Python 3 installed |
| Main programme | `Lab-6 Python Mini Project.py` |

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-folder>
```

Alternatively, download the repository as a ZIP file and extract it.

### 2. Run the programme

From the repository directory, run:

**Windows (Command Prompt or PowerShell)**

```bash
py "Lab-6 Python Mini Project.py"
```

If the `py` command is unavailable:

```bash
python "Lab-6 Python Mini Project.py"
```

**macOS / Linux**

```bash
python3 "Lab-6 Python Mini Project.py"
```

You can also open the `.py` file in Python IDLE and select **Run → Run Module**, or press **F5**.

## How to Use

When the programme starts, it displays a menu:

| Option | Action |
|---|---|
| `1` | Calculate and optionally save a result |
| `2` | Compare saved results |
| `3` | Exit the programme |

For a new calculation, enter:

| Input | Description | Example |
|---|---|---:|
| Day / Note | A label for identifying the calculation | Monday |
| Panel capacity | Solar panel capacity in kilowatts (kW) | `5` |
| Average sunlight hours | Average sunlight hours per day | `6` |
| Save record? | Enter `y` to save or `n` to skip | `y` |

Capacity and sunlight-hour values can be integers or decimals (for example, `5.5`).

The programme displays the estimated daily and monthly energy generation. If you save the result, it becomes available through **Compare Records**.

## Calculation Method

The estimates use the following assumptions:

- System efficiency: **80%**
- Month length: **30 days**

The calculations are:

```text
Daily generation   = Panel capacity (kW) × Sunlight hours × 0.80
Monthly generation = Daily generation × 30
```

For example, a 5 kW system receiving 6 hours of sunlight per day gives:

```text
Daily generation   = 5 × 6 × 0.80 = 24 kWh
Monthly generation = 24 × 30      = 720 kWh
```

These are simplified estimates. Actual generation depends on factors such as weather, shading, panel orientation, temperature, and system losses.

## Report Generation

The programme generates a file named `solar_report.txt` containing the saved calculations and summary statistics.

- The report is written to the programme's current working directory.
- Saving a calculation updates the report.
- The **Compare Records** option displays the saved results and updates the report.
- The report is overwritten whenever it is regenerated.

## Data Storage

**Important:** Calculation records are stored in memory and are available only while the programme is running. They are not automatically restored when the programme is started again.

The `solar_report.txt` file remains on disk after the programme exits, but it is a generated report, not a database from which the programme reloads previous records.

## Project Structure

```text
.
├── Lab-6 Python Mini Project.py   # Main Python application
├── README.md                      # Project documentation
└── solar_report.txt               # Generated report (created/updated at runtime)
```

`solar_report.txt` may not be present in a fresh clone; the programme creates it when a report is generated.

## Limitations

- Uses a fixed efficiency assumption of 80%.
- Assumes every month has 30 days.
- Does not account for live weather or location-specific solar irradiance.
- Does not persist calculation records between programme runs.
- Results are estimates and should not be treated as guaranteed system output.

## Possible Future Improvements

- Persist records using CSV, JSON, or SQLite.
- Allow users to configure system efficiency and month length.
- Include location-specific sunlight data.
- Add graphical comparisons and visual reports.
- Validate inputs and provide clearer error messages.

## Contributing

Suggestions and improvements are welcome. For substantial changes, consider opening an issue first to discuss the proposed feature.

## Licence

No licence is specified at present. Add a `LICENSE` file if you intend to make the project available for reuse under particular terms.
'''

path = Path("/mnt/data/README_GitHub.md")
path.write_text(readme, encoding="utf-8")
print(f"Created: {path}")
