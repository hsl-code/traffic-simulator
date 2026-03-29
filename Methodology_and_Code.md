Method Used
===========

Model Assumptions:
1. Journey times are a linear function of number of vehicles
2. Journey time in the tunnel is constant i.e. 4 minutes
3. The journey times in 'council_data.csv' are in units of minutes

Model Setup:
1. Vehicles are let into the network at every timestep
- the smaller the timestep, the better the approximation to cars simultaneously entiering the network
2. Timestep is currently set to 1 second

Description of Method to Calculate The Nash Equilibrium:
An algorithm has been developed to calculate the Nash Equilibrium for a given traffic netowrk.

Steps(high-level explanation):
1. Initialise count = 0 for each link, so that the journey times are provided by the intercepts of the linear model.
2. Roll a weighted die (35% for 'e' and 65% for 'f') to decide destination for the current incoming vehicle.
3. Use Dijkstra's algorithm to find optimal paths to all destinations.
4. Convert optimal path to chosen destination into arrays of 1's and 0's for each link at each time step, 1 being that the vehicle was present in the link at the corresponding timestep, 0 being that it wasn't.
6. Increment timestep, and update the traffic count for each link.
7. Repeat steps 2 to 6 until all vehicles have passed through the network.


Further experiments:
1. Decrease timestep
2. Vary incoming traffic distribution over time


Further model features to add:
1. Right-of-way at junctions e.g. which vehicles have priority over others at intersections?
2. Maximum capacity for each link
3. Realistic speed limits on each link
4. Non-trivial Waiting times at junctions

Plots
=====
Linear fit of journey time vs count: 'linear_fit_journey_times_vs_count.png'
Traffic Network: 'network_plot.png'


Further plots to add:
1. Plot of paths taken by vehicles at the Nash Equilibrium
2. Interactive plot of the traffic network with journey times as linear functions along each edge
- interactive meaning nodes can be moved around


Results
=======
Distribution of vehicles routes/strategies for each case(with tunnel, no tunnel) are saved
in nash_equilibrium.csv.

Expected improvements are logged to the 3rd and 2nd last lines of 'nash_equilibrium.log'.

Code Locations
==============
1. All source code to for fitting and calculation of the nash equilibrium are in src/
- nash_equilibrium.py is the top-level script that calculates the expected improvement of journey times
for the no tunnel and tunnel cases

2. There are some basic unit tests in the test/ folder


Instructions to run the code
============================
To run the code, run the following commands on the commandline:

```
cd vivacity_research_challenge/
python src/nash_equilibrium.py
```

Runtime Note:
The runtime of the program depends on the number of iterations the model runs for. It is currently set to 1000 so the program takes 20-30 minutes to run. To change the number of iterations, change the value of the ```num_iter``` variable in src/nash_equilibrium.py.

1. A plot of the traffic network will be shown.
2. A plot of the linear fit of journey times vs count will be shown.
3. Nash Equilibrium is calculated for the no tunnel and tunnel cases.
Results are saved to nash_equilibrium.csv.
4. Expected improvements to journey times are calculated and logged to 
the 2nd and 3rd last lines of nash_equilibrium.log 

To run the unit tests, run the following commands on the commandline:

```
cd vivacity_research_challenge/test/
python -m pytest .
```
