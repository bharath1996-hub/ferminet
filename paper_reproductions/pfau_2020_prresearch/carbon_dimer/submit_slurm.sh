#!/bin/bash
#SBATCH --job-name=ferminet_c2
#SBATCH --output=logs/%x_%j.out
#SBATCH --error=logs/%x_%j.err
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=72:00:00
#SBATCH --mem=128G

# SLURM submission script for C2 (carbon dimer)
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020)
#
# C2 is a challenging multi-reference molecule that tests the accuracy
# of the FermiNet on strongly correlated systems.
#
# Usage: sbatch submit_slurm.sh

echo "=========================================="
echo "Running FermiNet for C2 (carbon dimer)"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/pfau_2020_prresearch/carbon_dimer/config_c2.py"
output_dir="results/carbon_dimer/C2"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for C2"
