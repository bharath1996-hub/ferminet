#!/bin/bash
#SBATCH --job-name=ferminet_molecules
#SBATCH --output=logs/%x_%A_%a.out
#SBATCH --error=logs/%x_%A_%a.err
#SBATCH --array=0-7
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=72:00:00
#SBATCH --mem=128G

# SLURM submission script for Table II molecules
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table II
#
# Usage: sbatch submit_slurm.sh

# Array of molecules matching Table II
molecules=("LiH" "CH4" "NH3" "H2O" "C2H4" "O3" "C2H5OH" "bicyclobutane")

# Get the molecule for this array task
molecule=${molecules[$SLURM_ARRAY_TASK_ID]}

echo "=========================================="
echo "Running FermiNet for molecule: ${molecule}"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "SLURM Array Task ID: ${SLURM_ARRAY_TASK_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/pfau_2020_prresearch/table_II_molecules/config_molecules.py"
output_dir="results/table_II_molecules/${molecule}"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.system.molecule_name ${molecule} \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for molecule: ${molecule}"
