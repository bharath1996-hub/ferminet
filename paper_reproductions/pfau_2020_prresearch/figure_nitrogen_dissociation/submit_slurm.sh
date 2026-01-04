#!/bin/bash
#SBATCH --job-name=ferminet_n2_dissoc
#SBATCH --output=logs/%x_%A_%a.out
#SBATCH --error=logs/%x_%A_%a.err
#SBATCH --array=0-16
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=72:00:00
#SBATCH --mem=128G

# SLURM submission script for N2 dissociation curve
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Figure 4
#
# This calculates the full dissociation curve for N2 molecule
# at multiple bond length multiples of the equilibrium distance.
#
# Usage: sbatch submit_slurm.sh

# Array of bond length multiples for dissociation curve
# Equilibrium bond length is 1.129978 Å (from G3 dataset)
bond_multiples=(0.8 0.9 1.0 1.1 1.2 1.3 1.4 1.5 1.6 1.7 1.8 2.0 2.2 2.5 3.0 3.5 4.0)

# Get the bond length multiple for this array task
bond_multiple=${bond_multiples[$SLURM_ARRAY_TASK_ID]}

echo "=========================================="
echo "Running FermiNet for N2 dissociation"
echo "Bond length multiple: ${bond_multiple}"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "SLURM Array Task ID: ${SLURM_ARRAY_TASK_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/pfau_2020_prresearch/figure_nitrogen_dissociation/config_n2_dissociation.py"
output_dir="results/n2_dissociation/bond_${bond_multiple}"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.system.bond_length_multiple ${bond_multiple} \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for N2 at bond length multiple: ${bond_multiple}"
