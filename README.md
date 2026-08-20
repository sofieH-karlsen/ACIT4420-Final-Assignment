# ACIT4420-FinalAssignment
This package and script was developed as part of the exam for the course **ACIT4420: Problem-solving with Scripting** at OsloMet
## Overview
1. [Courier Optimizer package](#courier-optimizer)
2. [Conway’s Game of Life](#conways-game-of-life)
3. [Example input files](#example-input-files)

## Courier Optimizer
The 'CourierOptimize' package calculates an efficient delivery route from a depot to multiple customer locations, while taking into account the delivery priorities.

### Structure of the package
```bash
CourierOptimizer
├── modules
│   ├── __init__.py
│   ├── calculateDistance.py
│   ├── formatTime.py
│   ├── logger\_config.py
│   ├── optimizer.py
│   ├── staticValues.py
│   └── validateDelivery.py
├── main.py
├── requirements.txt
└── setup.py
```

### Installation
The package can simply be installed by running\
`pip install "git+https://github.com/sofieH-karlsen/acit4420-final-assignment.git@main#egg=courieroptimizer&subdirectory=CourierOptimizer"`\
Together with the package this wil also install the requirements noted in `requirements.txt`.

### Usage
Once the package is installed and an _deliveries.csv_ is created(_Example can be found in the repository or [further down](#example-input-files))\
It can be run with the command `optimizer` followed these four arguments
- `<latitude of the depot>`
- `<longditude of the depot>`
-  `<objective of the route>` - one of three possibilities [`fastest`,`cheapest` or `greenest`]
-  `<mode of transport for the route>` - one of three possibilities [`car`,`bike` or `walk`]

```bash
# Example
optimizer 59.9139 10.7522 fastest car
```

#### Example outputs
```bash
# Example output
-----RUN SUMMARY-----
Parameters:
 Depot = (59.9139,10.7522)
 Objective = fastest
 Mode = car

Static Parameters:
 Input file = deliveries.csv
 Priority weights = (High: 0.6, Medium: 1.0, Low: 1.2)

INPUT:
    rows read: 10
    rows accepted: 5
    rows rejected: 5 (see rejected.csv)

TOTALS:
    Stops: 6 (depot included)
    Total distance: 32.18 km
    Total time (travelled): 00:39 (hh:mm)
    Total cost: 128.72 NOK
    Total COS2: 3861.51 g

Run started
 2025-11-24 21:02:34.446385
Run ended
 2025-11-24 21:02:34.472988 (duration 0.0266s)
```
Together with this it will also output a  _route.csv_, possible _rejected.csv_ and a _run.log_.

These contain the full route, example
```csv
stop,customer,distance,cumulative_distance,eta(hh:mm),cost(NOK),co2(g)

0,depot,0,0,0,0,0

1,Alice,4.23,4.23,00:05,16.94,508.19

2,Daniel,3.44,7.68,00:04,13.78,413.37

3,Georg,9.29,16.97,00:11,37.15,1114.39

4,Charlie,3.67,20.63,00:04,14.66,439.84

5,Ingrid,5.76,26.39,00:07,23.03,690.93

6,depot,5.79,32.18,00:07,23.16,694.8
```

The rows with non-valid data from _deliveries.csv_, example
```csv
customer,latitude,longitude,priority,weight_kg

Benny,100.3,10.23,low,2.0

Elling,59.9189,10.7682,very high,5.0

Fredrik,60.32,-190.3,medium,3.0

Helene,59.8994,10.7803,low,-4.0

Jenny,59.9222,10.7358,medium,syv
```

and a log of the run, example
```bash
2025-11-24 21:02:34 - INFO - start
2025-11-24 21:02:34 - INFO - Parameters: Depot = (59.9139,10.7522), Objective = fastest, Mode = car
2025-11-24 21:02:34 - INFO - Static Parameters: Input file = deliveries.csv, Priority weights = (High: 0.6, Medium: 1.0, Low: 1.2)

2025-11-24 21:02:34 - WARNING - 100.3 and/or 10.23 is not within the range of lat(-90 to 90) or long(-180 to 180)
2025-11-24 21:02:34 - INFO - Row 2 Skipped because of non-valid data, added to rejected.csv

2025-11-24 21:02:34 - WARNING - 'very high', does not match one of the pre-defined priority categories(low | medium | high)
2025-11-24 21:02:34 - INFO - Row 5 Skipped because of non-valid data, added to rejected.csv

2025-11-24 21:02:34 - WARNING - 60.32 and/or -190.3 is not within the range of lat(-90 to 90) or long(-180 to 180)
2025-11-24 21:02:34 - INFO - Row 6 Skipped because of non-valid data, added to rejected.csv

2025-11-24 21:02:34 - WARNING - -4.0, weight can not be a negative number
2025-11-24 21:02:34 - INFO - Row 8 Skipped because of non-valid data, added to rejected.csv

2025-11-24 21:02:34 - WARNING - 'syv', is not a numeric string
2025-11-24 21:02:34 - INFO - Row 10 Skipped because of non-valid data, added to rejected.csv

2025-11-24 21:02:34 - INFO - Totals:
2025-11-24 21:02:34 - INFO -   Total stops: 6
2025-11-24 21:02:34 - INFO -   Total distance: 32.18 km
2025-11-24 21:02:34 - INFO -   Total time(travel): 00:39 (hh:mm)
2025-11-24 21:02:34 - INFO -   Total cost: 128.72 NOK
2025-11-24 21:02:34 - INFO -   Total CO2: 3861.51 g

2025-11-24 21:02:34 - INFO - Full route in route.csv

2025-11-24 21:02:34 - INFO - end
2025-11-24 21:02:34 - INFO - Function 'main' executed in 0.0266s
============================================================

```

## Conway’s Game of Life
This program simulates Conway’s Game of Life, taking an initial pattern of "on" and "off" cells on a grid and evolving it based on four rules ([source](10.4249/scholarpedia.1816)).

1. Any ‘on’ cell (at time t-1) with fewer than two ‘on’ neighbours (at t -1) transitions to an ‘off’ state at time t
2. Any ‘on’ cell (t -1) with two or three ‘on’ neighbours (t -1) remains ‘on’ at time t
3. Any ‘on’ cell (t -1) with more than three ‘on’ neighbours (t -1) transitions to an ‘off’ state at time t
4. And ‘off’ cell (t -1) with exactly three ‘on’ neighbours (t -1) transitions to an ‘on’ state at time t\

Outputting a file, _genData.json_, containing the positions of each "on" cell, and a file displaying each generation of the grid, _genStates.txt_.

### Structure of the program
```bash
GameOfLife
├── modules
│   ├── nextGen.py
│   ├── patternsReader.py
│   ├── printGrid.py
│   ├── runner.py
│   └── writeToFile.py
└── main.py
```

### Usage
The program can run by running the _main.py_ file together with two arguments
- `<generations>` - the number of generation you want the program to run
- `<increments>` - at what increments you want the grid to be printed in the console

The initial pattern you want to run should be specified in a _pattern.json_ file (Example found in repository or [further down](#example-input-files)).\
The placement of the pattern file should be on the same level you run the main file from.\
e.g,
- if you run the file from the main directory (_acit4420-finalassignment_),\
`python GameOfLife/main.py <generations> <increments>`\
The _pattern.json_ should be in the main directory.
- if you run the file from within _GameOfLife_,\
`python main.py <generations> <increments>`\
The pattern should be within the _GameOFLife_ folder

#### Example outputs
```bash
# Console Output
=====Generation 0 =====
Coordinates of currently alive cells are [(6, 2), (6, 3), (6, 4), (7, 2), (7, 3)]
............
............
......♡♡....
......♡♡....
......♡.....
............
............
............

=====Generation 1=====
Coordinates of currently alive cells are {(7, 4), (6, 2), (6, 4), (7, 2), (5, 3)}
............
............
......♡♡....
.....♡......
......♡♡....
............
............
............
```

```json
# genData.json
[
  {
    "generation": 0,
    "alive_cells": "[[6,2],[6,3],[6,4],[7,2],[7,3]]"
  },
  {
    "generation": 1,
    "alive_cells": "[[5,3],[6,2],[6,4],[7,2],[7,4]]"
  }
]
```
```txt
# genStates.txt
===== Generation 0 =====
............
............
......♡♡....
......♡♡....
......♡.....
............
............
............

===== Generation 1 =====
............
............
......♡♡....
.....♡......
......♡♡....
............
............
............
```

## Example Input files

### deliveries.csv
```csv
customer,latitude,longitude,priority,weight_kg
Alice,59.9312,10.6845,high,4.3
Benny,100.30,10.23,low,2
Charlie,59.8978,10.8124,medium,3.5
Daniel,59.9561,10.7213,low,3
Elling,59.9189,10.7682,very high,5
Fredrik,60.32,-190.3,medium,3
Georg,59.8754,10.7642,high,2
Helene,59.8994,10.7803,low,-4
Ingrid,59.9489,10.8291,medium,7
Jenny,59.9222,10.7358,medium,syv
```

### pattern.json
```json
{
  "width": 12,
  "height": 8,
  "alive_cells": [
    [6,2],[6,3],[6,4],[7,2],[7,3]
  ]
}
```
