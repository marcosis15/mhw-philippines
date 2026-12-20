# Limitations

Written down as I find them, not at the end.

## Data: OISST

### Resolution vs. reef scale
OISST is 0.25° (~28 km), while reefs are mapped at meters. Many coastal pixels are masked as land or mixed with land, so reefs close to shore may fall into missing pixels. (Handled in Phase 3B by linking reefs to the nearest valid ocean pixel.)

### Surface temperature, not reef-depth temperature
Satellites measure the temperature at the sea surface. Corals live below the surface, where temperatures can be cooler or warmer depending on mixing, so surface heat stress is only an approximation of what corals experience.

### Input data changes over time (e.g., 2016)
OISST v2.1 changed its inputs starting in 2016, including adding Argo float data. Part of any jump around 2016 could come from the change in instruments rather than from the ocean.

### Preliminary vs. final data
The newest ~2 weeks of OISST are preliminary and get replaced later. I use only the final dataset and stop at 2025, so this doesn't affect my results, but anyone extending the analysis to recent weeks would need to account for it.

## Study area

### Disputed waters
The western part of the box (West Philippine Sea / Kalayaan Island Group) is disputed territory. It is included because of data coverage and documented reef impacts, not to take a political position on boundaries.
