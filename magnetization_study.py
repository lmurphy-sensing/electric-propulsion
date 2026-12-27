import numpy as np
import matplotlib.pyplot as plt


# Fundamental physical constants
e = 1.602e-19          # Elementary charge [C]
m_e = 9.109e-31        # Electron mass [kg]
amu = 1.66054e-27      # Atomic mass unit [kg]

# Xenon ion mass
m_i = 131.293 * amu    # [kg]

# Hall thruster operating parameters
V_d = 300              # Discharge voltage [V]
L = 0.03               # Channel length [m]
E = V_d / L            # Electric field [V/m]

# Particle energies
K_e = 20               # Electron perpendicular energy [eV]
K_i = 300              # Ion perpendicular energy [eV]

# Magnetic field ranging from 5 mT to 50 mT
B = np.linspace(0.005, 0.050, 500)

# Convert energy from eV to Joules
K_e_J = K_e * e
K_i_J = K_i * e

# Calculate perpendicular velocities
v_e = np.sqrt(2 * K_e_J / m_e)
v_i = np.sqrt(2 * K_i_J / m_i)

print(f"Electron velocity: {v_e:.3e} m/s")
print(f"Xenon ion velocity: {v_i:.3e} m/s")

# Calculate Larmor radii [m]
r_e = (m_e * v_e) / (e * B)
r_i = (m_i * v_i) / (e * B)

# Normalize Larmor radii by channel length
r_e_normalized = r_e / L
r_i_normalized = r_i / L

plt.figure(figsize=(9, 6))

plt.semilogy(B * 1000, r_e * 1000,
             label="Electron", linewidth=2)

plt.semilogy(B * 1000, r_i * 1000,
             label="Xenon Ion", linewidth=2)

plt.axhline(L * 1000, color="black",
            linestyle="--", label="Channel Length")

plt.xlabel("Magnetic Field Strength (mT)")
plt.ylabel("Larmor Radius (mm)")
plt.title("Particle Magnetization in a Hall Effect Thruster")
plt.legend()
plt.grid(True, which="both", alpha=0.3)

plt.tight_layout()
plt.savefig("larmor_radius.png", dpi=300)

# Create figure
plt.figure(figsize=(9, 6))

# Plot electron Larmor radius
plt.semilogy(B * 1000, r_e * 1000,
             color='blue', linewidth=2,
             label='Electron')

# Plot xenon ion Larmor radius
plt.semilogy(B * 1000, r_i * 1000,
             color='red', linewidth=2,
             label='Xenon Ion (Xe⁺)')

# Plot characteristic channel length
plt.axhline(y=L * 1000, color='black',
            linestyle='--', linewidth=1.5,
            label='Channel Length')

# Format figure
plt.xlabel('Magnetic Field Strength (mT)')
plt.ylabel('Larmor Radius (mm)')
plt.title('Effect of Magnetic Field Strength on Larmor Radius')

plt.grid(True, which='both', alpha=0.3)
plt.legend()
plt.tight_layout()

# Save figure
plt.savefig('larmor_radius.png', dpi=300)

# Display figure

plt.show()

# ==========================================
# Propellant Comparison Study
# ==========================================

# Calculate critical magnetic field strengths
B_crit_e = (m_e * v_e) / (e * L)
B_crit_i = (m_i * v_i) / (e * L)

print("\nCritical Magnetic Field Strengths")
print(f"Electron: {B_crit_e * 1000:.3f} mT")
print(f"Xenon Ion: {B_crit_i * 1000:.3f} mT")


# Define propellant atomic masses [kg]
propellants = {
    "Xenon": 131.293 * amu,
    "Krypton": 83.798 * amu,
    "Argon": 39.948 * amu
}

plt.figure(figsize=(9, 6))

for name, mass in propellants.items():

    # Calculate ion exhaust velocity
    velocity = np.sqrt(2 * e * V_d / mass)

    # Calculate critical magnetic field
    B_crit = (mass * velocity) / (e * L)

    # Calculate Larmor radius
    radius = (mass * velocity) / (e * B)

    plt.semilogy(B * 1000, radius * 1000,
                 linewidth=2, label=name)

    print(f"{name}: {B_crit * 1000:.2f} mT")

plt.axhline(L * 1000, color='black',
            linestyle='--', label='Channel Length')

plt.xlabel('Magnetic Field Strength (mT)')
plt.ylabel('Ion Larmor Radius (mm)')
plt.title('Effect of Propellant Selection on Ion Magnetization')

plt.grid(True, which='both', alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig('propellant_comparison.png', dpi=300)
plt.show()

# ==========================================
# Hall Thruster Miniaturization Study
# ==========================================

# Channel length sweep [m]
L_range = np.linspace(0.005, 0.050, 500)

# Critical magnetic field strengths [T]
B_crit_e_L = (m_e * v_e) / (e * L_range)
B_crit_i_L = (m_i * v_i) / (e * L_range)

# Electric field strength [V/m]
E_range = V_d / L_range

plt.figure(figsize=(9, 6))

# Electron critical magnetic field
plt.semilogy(L_range * 1000,
             B_crit_e_L * 1000,
             label='Electron', color='blue', linewidth=2)

# Ion critical magnetic field
plt.semilogy(L_range * 1000,
             B_crit_i_L * 1000,
             label='Xenon Ion', color='red', linewidth=2)

plt.xlabel('Channel Length (mm)')
plt.ylabel('Critical Magnetic Field (mT)')
plt.title('Effect of Hall Thruster Miniaturization on Magnetization')

plt.grid(True, which='both', alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig('miniaturization_study.png', dpi=300)
plt.show()

# ==========================================
# E x B Drift Analysis
# ==========================================

# Calculate drift velocity [m/s]
v_drift = E / B

# Convert to km/s
v_drift_km = v_drift / 1000

# Plot drift velocity
plt.figure(figsize=(9, 6))

plt.plot(B * 1000, v_drift_km,
         color='purple',
         linewidth=2,
         label='E × B Drift Velocity')

plt.xlabel('Magnetic Field Strength (mT)')
plt.ylabel('Drift Speed (km/s)')
plt.title('Effect of Magnetic Field Strength on E × B Drift')

plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig('exb_drift.png', dpi=300)
plt.show()