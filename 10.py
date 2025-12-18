import matplotlib.pyplot as plt
from pynep.calculate import NEP
from pynep.select import FarthestPointSample
from ase.io import read, write
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler  
from matplotlib import rcParams
from matplotlib.colors import LinearSegmentedColormap

# Read train.xyz and calculate descriptors
a = read("train.xyz", ":")
calc = NEP("nep.txt")
descriptors = np.array([np.mean(calc.get_descriptor(i), axis=0) for i in a])

# Calculate the energies
energies = []
for i in a:
    i.set_calculator(calc)
    energies.append(i.get_potential_energy() / len(i))
    
energies = np.array(energies)

# Plot the PCA
def cm(x):
    return 0.393700787 * x

scale = 1.0
golden_ratio = 1
fig_width = cm(10)
fig_height = scale * golden_ratio * fig_width

rcParams['figure.dpi'] = 300
rcParams['figure.figsize'] = [fig_width, fig_height]
rcParams['font.family'] = 'serif'
rcParams['mathtext.fontset'] = 'cm'
rcParams['font.size'] = 8
rcParams['xtick.labelsize'] = 7
rcParams['ytick.labelsize'] = 7
rcParams['legend.fontsize'] = 6
rcParams['lines.markersize'] = 3.5
rcParams['lines.linewidth'] = 0.4
rcParams["legend.handlelength"] = 1.0

# Fit standardizer to all descriptors
scaler = StandardScaler()
scaler.fit(descriptors)

# Standardize all descriptors
descriptors = scaler.transform(descriptors)

# Fit PCA to the standardized descriptors
pca = PCA(n_components=3, svd_solver='full')
pca.fit(descriptors)
descriptors_pc = pca.transform(descriptors)

# Create a custom colormap from white to blue to deep blue
colors = ['#FFFFFF', '#1f77b4', '#004080']  # White to blue to deep blue
cmap = LinearSegmentedColormap.from_list('nature_cmap', colors)

# Plot all descriptors
plt.figure(frameon=False)  # Remove the border
plt.tick_params(left=False, right=False, labelleft=False, labelbottom=False, bottom=False)

# Scatter plot with the new colormap
scatter = plt.scatter(descriptors_pc[:, 0], descriptors_pc[:, 2], c=energies, lw=0.07, ec='k', cmap=cmap, vmin=-8.0, vmax=-2.0)

# Add colorbar with the new colormap, shrink it and rotate 180 degrees
cb = plt.colorbar(scatter, orientation='horizontal', shrink=0.4, aspect=10, pad=0.02)
cb.ax.xaxis.set_ticks_position('top')  # Move ticks to the top side
cb.ax.xaxis.set_label_position('top')  # Move label to the top side
cb.ax.set_xlabel('E/atom (eV)', labelpad=10, fontsize=7)  # Set label and its position

# Rotate colorbar 180 degrees and place it below E/atom
cb.ax.invert_yaxis()
cb.ax.set_position([0.1, 0.02, 0.8, 0.05])  # Adjust colorbar position: [left, bottom, width, height]

plt.axis('equal')
plt.tight_layout(pad=0.10)

# Save the figure
plt.savefig('sketch-map13.png', pad_inches=cm(0.5))
plt.savefig('sketch-map13.pdf', pad_inches=cm(0.5))

plt.show()

