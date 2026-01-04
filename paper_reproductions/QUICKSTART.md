# Quick Start Guide

This guide will get you running FermiNet paper reproductions in 5 minutes.

## Step 1: Install FermiNet (2 minutes)

```bash
# Create virtual environment
python3 -m venv ~/venv/ferminet
source ~/venv/ferminet/bin/activate

# Install FermiNet
cd /home/user/ferminet
pip install -e .

# For GPU support (highly recommended)
pip install --upgrade "jax[cuda]" -f https://storage.googleapis.com/jax-releases/jax_releases.html
```

## Step 2: Test Installation (1 minute)

```bash
# Quick test with hydrogen atom (should complete in ~5 minutes)
ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom H \
         --config.batch_size 256 \
         --config.optim.iterations 100 \
         --config.pretrain.iterations 10
```

If this runs without errors, you're ready!

## Step 3: Run Your First Full Calculation (2 minutes to start)

### Option A: Single Atom (Local/Interactive)

```bash
# Lithium atom - completes in ~10-18 hours
ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom Li \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path results/Li
```

Monitor progress:
```bash
tail -f results/Li/train_stats.csv
```

### Option B: HPC Cluster (Batch)

**For SLURM:**
```bash
cd paper_reproductions/pfau_2020_prresearch/table_I_atoms
sbatch submit_slurm.sh
```

**For PBS:**
```bash
cd paper_reproductions/pfau_2020_prresearch/table_I_atoms
qsub ../hpc_scripts/pbs_templates/submit_atoms_pbs.sh
```

Check status:
```bash
# SLURM
squeue -u $USER

# PBS
qstat -u $USER
```

## What's Next?

### Reproduce Table I (All First-Row Atoms)
```bash
cd paper_reproductions/pfau_2020_prresearch/table_I_atoms
sbatch submit_slurm.sh  # Submits all 10 atoms
```

### Reproduce Table II (Molecules)
```bash
cd paper_reproductions/pfau_2020_prresearch/table_II_molecules
sbatch submit_slurm.sh  # Submits all 8 molecules
```

### Reproduce N2 Dissociation Curve
```bash
cd paper_reproductions/pfau_2020_prresearch/figure_nitrogen_dissociation
sbatch submit_slurm.sh  # Submits all 17 points
```

## Understanding the Results

After a calculation completes, check:

```bash
# View final energy
tail results/your_system/train_stats.csv

# Or use Python
python3 << EOF
import pandas as pd
import numpy as np

stats = pd.read_csv('results/your_system/train_stats.csv')
final = stats.iloc[-len(stats)//10:]  # Last 10%
energy = final['energy'].mean()
error = final['energy'].sem()

print(f"Energy: {energy:.6f} ± {error:.6f} Ha")
EOF
```

## Common Adjustments

### Reduce Memory Usage
```bash
--config.batch_size 2048  # Lower batch size
```

### Faster Testing
```bash
--config.optim.iterations 10000  # Fewer iterations
```

### Change GPU Selection
```bash
CUDA_VISIBLE_DEVICES=0 ferminet ...  # Use GPU 0
```

## Troubleshooting

### "Out of memory" error
→ Reduce batch size: `--config.batch_size 2048`

### "No GPU found"
→ Check CUDA installation: `nvidia-smi`
→ Reinstall JAX with CUDA support (see Step 1)

### Energy diverges (becomes NaN)
→ Reduce learning rate: `--config.optim.lr.rate 0.01`

### Job stuck in queue
→ Check HPC queue limits: `squeue` or `qstat`
→ Reduce requested resources in submit script

## Full Documentation

- **Complete guide:** `README.md`
- **All systems:** `SYSTEMS_SUMMARY.md`
- **PBS/Torque guide:** `hpc_scripts/PBS_GUIDE.md`

## Quick Reference

### File Locations

```
paper_reproductions/
├── README.md                          ← Full documentation
├── QUICKSTART.md                      ← This file
├── SYSTEMS_SUMMARY.md                 ← All 48 calculations
├── pfau_2020_prresearch/             ← Paper 1
│   ├── table_I_atoms/                ← 10 atoms
│   ├── table_II_molecules/           ← 8 molecules
│   ├── figure_nitrogen_dissociation/ ← 17 N2 points
│   ├── table_hydrogen_chains/        ← 4 H chains
│   └── carbon_dimer/                 ← C2
└── spencer_2020_neurips/             ← Paper 2
    ├── bicyclobutane_butadiene/      ← 6 geometries
    └── cyclobutadiene/               ← 2 geometries
```

### Command Templates

**Run specific atom:**
```bash
ferminet --config <config_file> --config.system.atom <ATOM> --config.log.save_path results/<ATOM>
```

**Run specific molecule:**
```bash
ferminet --config <config_file> --config.system.molecule_name <MOLECULE> --config.log.save_path results/<MOLECULE>
```

**Run hydrogen chain:**
```bash
ferminet --config <config_file> --config.system.natoms <N> --config.log.save_path results/H<N>
```

**Run N2 at specific bond length:**
```bash
ferminet --config <config_file> --config.system.bond_length_multiple <MULTIPLE> --config.log.save_path results/N2_<MULTIPLE>
```

## Example: Complete Workflow

```bash
# 1. Install
source ~/venv/ferminet/bin/activate

# 2. Quick test (5 min)
ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom H \
         --config.batch_size 256 \
         --config.optim.iterations 100 \
         --config.pretrain.iterations 10

# 3. Submit all atoms (if HPC)
cd paper_reproductions/pfau_2020_prresearch/table_I_atoms
sbatch submit_slurm.sh

# 4. Monitor
squeue -u $USER
tail -f logs/ferminet_atoms_*.out

# 5. Check results when done
python3 << 'EOF'
import pandas as pd
import numpy as np
import glob

for file in glob.glob('results/table_I_atoms/*/train_stats.csv'):
    atom = file.split('/')[-2]
    stats = pd.read_csv(file)
    final = stats.iloc[-len(stats)//10:]
    energy = final['energy'].mean()
    error = final['energy'].sem()
    print(f"{atom:3s}: {energy:10.6f} ± {error:.6f} Ha")
EOF
```

## Support

- **FermiNet issues:** https://github.com/google-deepmind/ferminet/issues
- **Paper references:** See `README.md`
- **HPC help:** Consult your system administrator

## Success Checklist

- [ ] FermiNet installed
- [ ] GPU detected (check with `nvidia-smi`)
- [ ] Quick test completed successfully
- [ ] First full calculation submitted
- [ ] Know how to monitor progress
- [ ] Know how to analyze results

You're ready to reproduce the papers! 🚀
