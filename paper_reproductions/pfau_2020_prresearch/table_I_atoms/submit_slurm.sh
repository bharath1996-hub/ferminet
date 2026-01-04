#!/bin/bash
#SBATCH --job-name=ferminet_atoms
#SBATCH --output=logs/%x_%A_%a.out
#SBATCH --error=logs/%x_%A_%a.err
#SBATCH --array=0-9
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=48:00:00
#SBATCH --mem=64G

# SLURM submission script for Table I atoms
# Submits all 10 atoms as an array job for HPC systems using SLURM
#
# Usage: sbatch submit_slurm.sh
#
# Adjust the SLURM parameters above based on your HPC system requirements.

# Load required modules (adjust for your HPC system)
# module load python/3.9
# module load cuda/11.0
# module load cudnn/8.0

# Activate virtual environment
# source ~/venv/ferminet/bin/activate

# Array of atoms matching Table I
atoms=("H" "He" "Li" "Be" "B" "C" "N" "O" "F" "Ne")

# Get the atom for this array task
atom=${atoms[$SLURM_ARRAY_TASK_ID]}

echo "=========================================="
echo "Running FermiNet for atom: ${atom}"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "SLURM Array Task ID: ${SLURM_ARRAY_TASK_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py"
output_dir="results/table_I_atoms/${atom}"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.system.atom ${atom} \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for atom: ${atom}"
