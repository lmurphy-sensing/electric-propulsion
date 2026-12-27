# Research Question: How small can a Hall thruster get?

My background is in electrical engineering (electromagnetics). This study rearches the fundamentals of Hall effect thruster functoinality.

**How can the same magnetic field make electrons move in tight circles while xenon ions travel almost straight out of the thruster?**

I used Python to compare the size of each particle’s orbit (its Larmor radius) with the length of the discharge channel. Then I got curious about what happens when you shrink the thruster. Does making it smaller actually make it more efficient?

## Results

I started with a 30 mm channel, a 300 V discharge voltage and a 20 mT magnetic field. I assumed 20 eV of perpendicular energy for electrons and 300 eV for single charged xenon ions.

At that field strength, I got an electron Larmor radius of **0.75 mm** and a xenon ion radius of **1.43 m**. That’s a pretty big difference for two particles in the same field. The electron can complete a tight orbit, while the ion only travels a small fraction of the distance it would need to curve around.

![Electron and xenon ion Larmor radii stay on opposite sides of the 30 mm channel length from 5 to 50 mT.](larmor_radius.png)

I also tried krypton and argon. At the same voltage, lighter ions move faster but carry less momentum. That gives them a smaller Larmor radius.

## What happens if I cut the channel length in half?

I initially thought doubling the magnetic field would slow down the electrons’ drift around the channel. However, I kept the voltage at 300 V while halving the length also doubles the electric field.

The drift speed depends on the ratio of those fields, so the two changes cancel out.

$$v_{E\times B}=\frac{E}{B}=\frac{V_d}{BL}$$

| Channel length | Magnetic field | Electric field | Drift speed |
|---|---|---|---|
| 30 mm | 20 mT | 10 kV/m | 500 km/s |
| 15 mm | 20 mT | 20 kV/m | 1,000 km/s |
| 15 mm | 40 mT | 20 kV/m | 500 km/s |

![Doubling the magnetic field as the channel length halves keeps the drift speed at 500 km/s.](fig3_drift.png)

## Parametric Study 

By research HET efficiency I have identified the impact of  **shrinking specific dimensions**. For example: 

- **Design A** cuts the length and both radii in half. The thruster takes up less space, but each unit of plasma volume now has twice as much sidewall area.
- **Design B** cuts only the length in half. The thruster keeps its original diameter and the same sidewall area per unit of plasma volume.

![The sidewall area per unit volume doubles at half scale for Design A and stays constant for Design B.](fig4_walls.png)

That ratio tells me about geometry. To find out how much energy the plasma actually loses to the walls, I’d need to know the heat flux too. To compare overall efficiency, I’d measure thrust, total propellant flow and electrical input power for both designs.

## Run the study

I used Python, NumPy and Matplotlib. From the project folder, run these commands in your Python environment.

```bash
python -m pip install numpy matplotlib
python magnetization_study.py
python scaling_figures.py
```

Close each plot window to move to the next one. Both scripts save PNG files, so running them again replaces the previous plots.

- [magnetization_study.py](magnetization_study.py) explores particle motion across a range of field strengths, propellants and channel lengths.
- [scaling_figures.py](scaling_figures.py) compares the two magnetic field strategies and the two ways to shrink the channel.
- [My LaTeX write-up](bn-wall.tex) goes through the math, assumptions and efficiency calculations.

I used uniform fields and fixed particle energies for this study. The model leaves out collisions and changes in the plasma that could affect the fields.

## Sources

[Goebel and Katz, Fundamentals of Electric Propulsion, Chapter 7](https://descanso.jpl.nasa.gov/SciTechBook/series1/Goebel_07_Chap7_Hall.pdf) covers how Hall thrusters work. [Performance of a Low-Power Cylindrical Hall Thruster](https://ntrs.nasa.gov/citations/20070013885) gives an experimental perspective on running a small thruster at low power.
