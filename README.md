SOLAR ENERGY CALCULATOR
======================

Estimate daily and monthly solar energy generation, save calculations
during a session, and compare the results.


REQUIREMENTS
------------

+----------------+----------------------------------------------+
| Requirement    | Details                                      |
+----------------+----------------------------------------------+
| Python         | Python 3                                     |
| Program file   | Lab-6 Python Mini Project.py                 |
| Extra packages | None                                         |
+----------------+----------------------------------------------+


RUN THE PROGRAM
---------------

COMMAND PROMPT

1. Open Command Prompt.
2. Change to the folder containing the program:

   cd "C:\path\to\your\folder"

3. Run the program:

   py "Lab-6 Python Mini Project.py"

If the py command is unavailable, use:

   python "Lab-6 Python Mini Project.py"


POWERSHELL

1. Open PowerShell.
2. Change to the folder containing the program:

   Set-Location "C:\path\to\your\folder"

3. Run the program:

   py ".\Lab-6 Python Mini Project.py"

If the py command is unavailable, use:

   python ".\Lab-6 Python Mini Project.py"

Replace C:\path\to\your\folder with the actual folder path.


PYTHON IDLE

1. Open IDLE and select File > Open.
2. Open Lab-6 Python Mini Project.py.
3. Select Run > Run Module or press F5.
4. Enter your responses in the Python Shell.


MENU OPTIONS
------------

+--------+----------------------------------------------+
| Option | Action                                       |
+--------+----------------------------------------------+
| 1      | Calculate and optionally save a result       |
| 2      | Compare saved results                        |
| 3      | Exit                                         |
+--------+----------------------------------------------+


INPUTS FOR A CALCULATION
------------------------

+-------------------------+--------------------------------+---------+
| Prompt                  | What to enter                  | Example |
+-------------------------+--------------------------------+---------+
| Day / Note              | A label for the calculation    | Monday  |
| Panel capacity          | Capacity in kilowatts (kW)     | 5       |
| Average sunlight hours  | Sunlight hours per day         | 6       |
| Save record?            | Enter y to save or n to skip   | y       |
+-------------------------+--------------------------------+---------+

Capacity and sunlight hours must be numbers. Decimal values, such as 5.5,
are accepted.

The program displays estimated daily and monthly generation in
kilowatt-hours (kWh). Compare Records displays saved results and the
highest, lowest, average, and difference in daily generation.


CALCULATION
-----------

The estimate assumes 80% system efficiency and a 30-day month:

   Daily generation   = capacity (kW) * sunlight hours * 0.80
   Monthly generation = daily generation * 30

REPORT FILE
-----------

When you save a calculation, the program writes a structured ASCII report
to solar_report.txt. The report contains saved calculations and summary
statistics. Choosing Compare Records displays and updates the report.

The report is written in the program's current working folder and is
overwritten whenever it is updated. Records are kept in memory only for
the current run; the report file remains after the program exits.
