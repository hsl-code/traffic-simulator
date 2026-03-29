## Traffic Network Simulator

Traffic Network Simulator is a model for traffic networks with linear journey times along each route and computes the Nash Equilibrium for different road network configurations.

#### Overview

The traffic network is represented as a directed graph with nodes representing hubs to and from which citizens travel, and edges representing roads connecting such hubs. The vertices are labelled by the English alphabet.
 
#### Assumptions
In order to constrain the problem to a reasonable size to start off with, here are some assumptions made:

- There is only 1 origin, and 2 destinations
- 35% of trips are from hubs s to e, 65% to hub f
- Typical am peak: 400 total demand
- one can travel both ways through tunnel (i.e. the edge representing the tunnel is bidirectional)
- Tunnel is edge a_b
- The city is very interested in promoting use of public transport
- One can assume tunnel journey time is always 4 minutes
​