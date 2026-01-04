#!/bin/bash
#SBATCH --job-name=ferminet_h_chains
#SBATCH --output=logs/%x_%A_%a.out
#SBATCH --error=logs/%x_%A_%a.err
#SBATCH --array=0-3
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=72:00:00
#SBATCH --mem=128G

# SLURM submission script for hydrogen chains
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table VI
#
# Calculates H4, H6, H8, and H10 linear chains at 1.4 Å separation
#
# Usage: sbatch submit_slurm.sh

# Array of hydrogen chain lengths
natoms_array=(4 6 8 10)

# Get the chain length for this array task
natoms=${natoms_array[$SLURM_ARRAY_TASK_ID]}

echo "=========================================="
echo "Running FermiNet for H${natoms} chain"
echo "Inter-atomic distance: 1.4 Å"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "SLURM Array Task ID: ${SLURM_ARRAY_TASK_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/pfau_2020_prresearch/table_hydrogen_chains/config_hydrogen_chains.py"
output_dir="results/hydrogen_chains/H${natoms}_1.4A"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.system.natoms ${natoms} \
         --config.system.bond_length 1.4 \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for H${natoms} chain"
