# FermiNet Paper Reproductions

This directory contains comprehensive configuration files and scripts to reproduce all figures and tables from the two main FermiNet papers.

## Papers Covered

### Paper 1: Pfau et al., Physical Review Research (2020)
**Title:** Ab-Initio Solution of the Many-Electron Schrödinger Equation with Deep Neural Networks
**Authors:** David Pfau, James S. Spencer, Alexander G. de G. Matthews, W.M.C. Foulkes
**Reference:** Phys. Rev. Research 2, 033429 (2020)
**DOI:** [10.1103/PhysRevResearch.2.033429](https://doi.org/10.1103/PhysRevResearch.2.033429)
**arXiv:** [1909.02487](https://arxiv.org/abs/1909.02487)

### Paper 2: Spencer et al., NeurIPS Workshop (2020)
**Title:** Better, Faster Fermionic Neural Networks
**Authors:** James S. Spencer, David Pfau, Aleksandar Botev, W.M.C. Foulkes
**Reference:** NeurIPS Workshop on Machine Learning and the Physical Sciences (2020)
**arXiv:** [2011.07125](https://arxiv.org/abs/2011.07125)

## Directory Structure

```
paper_reproductions/
├── pfau_2020_prresearch/          # Paper 1 calculations
│   ├── table_I_atoms/             # First-row atoms (H-Ne)
│   ├── table_II_molecules/        # Small molecules
│   ├── figure_nitrogen_dissociation/  # N2 dissociation curve
│   ├── table_hydrogen_chains/     # H4, H6, H8, H10 chains
│   └── carbon_dimer/              # C2 molecule
└── spencer_2020_neurips/          # Paper 2 calculations
    ├── bicyclobutane_butadiene/   # Reaction pathway
    └── cyclobutadiene/            # Automerization
```

Each directory contains:
- `config_*.py`: FermiNet configuration file
- `submit_slurm.sh`: SLURM job submission script
- `run_*.sh`: Bash script with example commands (some directories)

## Quick Start

### Prerequisites

1. Install FermiNet:
```bash
pip install -e .
```

2. For GPU support (highly recommended):
```bash
pip install --upgrade jax jaxlib==0.1.57+cuda110 -f https://storage.googleapis.com/jax-releases/jax_releases.html
```
Note: Adjust CUDA version to match your system.

### Running Calculations

#### Option 1: Single Calculation (Local or Interactive)

Example: Running lithium atom from Table I:
```bash
ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom Li \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path results/table_I/Li
```

#### Option 2: HPC Batch Submission (SLURM)

Navigate to a specific directory and submit:
```bash
cd paper_reproductions/pfau_2020_prresearch/table_I_atoms
sbatch submit_slurm.sh
```

This will submit an array job for all systems in that category.

#### Option 3: HPC Batch Submission (PBS/Torque)

See the PBS script templates in the `hpc_scripts/` directory.

## Paper 1: Detailed Reproduction Guide

### Table I - First-Row Atoms (H through Ne)

**Systems:** H, He, Li, Be, B, C, N, O, F, Ne

**Directory:** `pfau_2020_prresearch/table_I_atoms/`

**Submit all atoms:**
```bash
cd pfau_2020_prresearch/table_I_atoms
sbatch submit_slurm.sh
```

**Submit individual atom:**
```bash
ferminet --config pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom C \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000
```

**Expected runtime:** ~6-24 hours per atom (GPU-dependent)

### Table II - Small Molecules

**Systems:** LiH, CH4, NH3, H2O, C2H4, O3, C2H5OH, Bicyclobutane

**Directory:** `pfau_2020_prresearch/table_II_molecules/`

**Submit all molecules:**
```bash
cd pfau_2020_prresearch/table_II_molecules
sbatch submit_slurm.sh
```

**Expected runtime:** ~24-72 hours per molecule

### Figure 4 - Nitrogen Dissociation Curve

**Description:** Complete dissociation curve for N2 from equilibrium to fully separated atoms

**Directory:** `pfau_2020_prresearch/figure_nitrogen_dissociation/`

**Bond length multiples:** 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 2.2, 2.5, 3.0, 3.5, 4.0

**Submit all points:**
```bash
cd pfau_2020_prresearch/figure_nitrogen_dissociation
sbatch submit_slurm.sh
```

**Expected runtime:** ~36-72 hours per point

### Table VI - Hydrogen Chains

**Systems:** H4, H6, H8, H10 (1.4 Å separation)

**Directory:** `pfau_2020_prresearch/table_hydrogen_chains/`

**Submit all chains:**
```bash
cd pfau_2020_prresearch/table_hydrogen_chains
sbatch submit_slurm.sh
```

**Expected runtime:** ~24-72 hours per chain (increases with chain length)

### Carbon Dimer (C2)

**Description:** Challenging multi-reference system

**Directory:** `pfau_2020_prresearch/carbon_dimer/`

**Submit:**
```bash
cd pfau_2020_prresearch/carbon_dimer
sbatch submit_slurm.sh
```

**Expected runtime:** ~48-72 hours

## Paper 2: Detailed Reproduction Guide

### Figure 1 - Bicyclobutane to Butadiene Transition

**Systems:** 6 geometries along reaction pathway
- bicbut: Bicyclobutane (reactant)
- con_TS: Conrotatory transition state
- dis_TS: Disrotatory transition state
- g-but: Gauche-butadiene
- gt-TS: Gauche to trans transition state
- t-but: Trans-butadiene (product)

**Directory:** `spencer_2020_neurips/bicyclobutane_butadiene/`

**Submit all geometries:**
```bash
cd spencer_2020_neurips/bicyclobutane_butadiene
sbatch submit_slurm.sh
```

**Expected runtime:** ~48-72 hours per geometry

### Figure 2 - Cyclobutadiene Automerization

**Systems:** 2 geometries
- cycbut-ground: Rectangular ground state
- cycbut-trans: Square transition state

**Directory:** `spencer_2020_neurips/cyclobutadiene/`

**Submit:**
```bash
cd spencer_2020_neurips/cyclobutadiene
sbatch submit_slurm.sh
```

**Expected runtime:** ~48-72 hours per geometry

## Computational Requirements

### Recommended Hardware

- **GPU:** NVIDIA GPU with ≥16 GB memory (V100, A100, or similar)
- **RAM:** 64-128 GB system memory
- **Storage:** 10-50 GB per calculation for checkpoints and results
- **CPUs:** 8+ cores per GPU

### Batch Size Recommendations

The default batch size is 4096. Adjust based on your GPU memory:
- **16 GB GPU:** 2048-4096
- **32 GB GPU:** 4096-8192
- **40-80 GB GPU:** 8192-16384

Example:
```bash
ferminet --config <config_file> --config.batch_size 2048 ...
```

## Output Files

Each calculation produces:
- `train_stats.csv`: Energy and acceptance probability per iteration
- `checkpoints/`: Model checkpoints (can be used for inference)
- Log files with detailed training progress

## HPC-Specific Notes

### SLURM Systems

All directories include `submit_slurm.sh` scripts configured with:
- Array jobs for multiple systems
- GPU resource requests
- 48-72 hour time limits
- 64-128 GB memory

**Customize for your system:**
Edit the `#SBATCH` directives in each script to match your HPC's:
- Partition names
- GPU types
- Memory limits
- Time limits

### PBS/Torque Systems

PBS script templates are provided in `hpc_scripts/pbs_templates/`.

Convert any SLURM script to PBS:
1. Replace `#SBATCH` with `#PBS`
2. Adjust resource requests to PBS format
3. Use `$PBS_ARRAYID` instead of `$SLURM_ARRAY_TASK_ID`

### Module Loading

Most HPC systems require loading modules. Add to each script after the job directives:

```bash
module load python/3.9
module load cuda/11.0
module load cudnn/8.0
source ~/venv/ferminet/bin/activate
```

## Post-Processing and Analysis

After calculations complete, analyze results:

```python
import pandas as pd
import numpy as np

# Load training statistics
stats = pd.read_csv('results/system_name/train_stats.csv')

# Get final energy estimate (last 10% of iterations)
final_iterations = stats.iloc[-len(stats)//10:]
energy = final_iterations['energy'].mean()
error = final_iterations['energy'].std() / np.sqrt(len(final_iterations))

print(f"Energy: {energy:.6f} ± {error:.6f} Ha")
```

## Hyperparameter Notes

### Network Architecture

All configurations use the standard FermiNet architecture from the papers:
- **Hidden dimensions:** (256, 32) × 4 layers
- **Determinants:** 16
- **Envelope:** Standard isotropic envelope

### Optimization

- **Optimizer:** KFAC (Kronecker-factored Approximate Curvature)
- **Learning rate:** 0.05
- **Iterations:** 1,000,000 (convergence typically occurs earlier)
- **Batch size:** 4096 (default)
- **Clipping:** 5σ local energy clipping

### Convergence

Monitor `train_stats.csv`:
- Energy should plateau after ~100k-500k iterations
- MCMC acceptance should be 40-60%
- If energy diverges, reduce learning rate

## Troubleshooting

### Out of Memory Errors

Reduce batch size:
```bash
--config.batch_size 2048
```

### Slow Training

- Ensure GPU is being used: Check logs for "GPU" mentions
- Use multiple GPUs if available (automatic with JAX)
- Reduce batch size if CPU bottleneck

### NaN in Energy

- Reduce learning rate: `--config.optim.lr.rate 0.01`
- Enable NaN reset: `--config.optim.reset_if_nan true`

## Citation

If you use these reproduction scripts, please cite the original papers:

```bibtex
@article{pfau2020ferminet,
  title={Ab-Initio Solution of the Many-Electron Schr{\"o}dinger Equation with Deep Neural Networks},
  author={D. Pfau and J.S. Spencer and A.G. de G. Matthews and W.M.C. Foulkes},
  journal={Phys. Rev. Research},
  year={2020},
  volume={2},
  issue={3},
  pages={033429},
  doi={10.1103/PhysRevResearch.2.033429}
}

@article{spencer2020better,
  title={Better, Faster Fermionic Neural Networks},
  author={James S. Spencer and David Pfau and Aleksandar Botev and W. M.C. Foulkes},
  year={2020},
  eprint={2011.07125},
  archivePrefix={arXiv},
  primaryClass={physics.comp-ph}
}
```

## Support

For issues with:
- **FermiNet itself:** https://github.com/google-deepmind/ferminet/issues
- **Reproduction scripts:** Open an issue in this repository
- **Original papers:** Refer to the publications

## Summary of All Calculations

### Paper 1 (Pfau 2020)
- **10 atoms** (Table I)
- **8 molecules** (Table II)
- **17 points** on N2 dissociation curve (Figure 4)
- **4 hydrogen chains** (Table VI)
- **1 carbon dimer**

**Total: 40 independent calculations**

### Paper 2 (Spencer 2020)
- **6 geometries** for bicyclobutane-butadiene (Figure 1)
- **2 geometries** for cyclobutadiene (Figure 2)

**Total: 8 independent calculations**

### Grand Total: 48 calculations

**Estimated total GPU-hours:** ~2,000-3,000 hours (depending on hardware)
