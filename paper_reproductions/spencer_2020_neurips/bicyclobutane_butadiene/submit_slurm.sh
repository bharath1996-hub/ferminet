#!/bin/bash
#SBATCH --job-name=ferminet_bicbut
#SBATCH --output=logs/%x_%A_%a.out
#SBATCH --error=logs/%x_%A_%a.err
#SBATCH --array=0-5
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=72:00:00
#SBATCH --mem=128G

# SLURM submission script for bicyclobutane to butadiene transition
# Reference: Spencer et al., "Better, Faster Fermionic Neural Networks" (2020)
#           Figure 1
#
# Usage: sbatch submit_slurm.sh

# Array of geometries along the reaction pathway
geometries=("bicbut" "con_TS" "dis_TS" "g-but" "gt-TS" "t-but")

# Get the geometry for this array task
geometry=${geometries[$SLURM_ARRAY_TASK_ID]}

echo "=========================================="
echo "Running FermiNet for bicbut-butadiene transition"
echo "Geometry: ${geometry}"
echo "SLURM Job ID: ${SLURM_JOB_ID}"
echo "SLURM Array Task ID: ${SLURM_ARRAY_TASK_ID}"
echo "Node: ${SLURMD_NODENAME}"
echo "=========================================="

# Configuration and output paths
config_file="paper_reproductions/spencer_2020_neurips/bicyclobutane_butadiene/config_bicbut_transition.py"
output_dir="results/bicbut_butadiene/${geometry}"
mkdir -p ${output_dir}
mkdir -p logs

# Run FermiNet
ferminet --config ${config_file} \
         --config.system.geometry_name ${geometry} \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path ${output_dir}

echo "Calculation completed for geometry: ${geometry}"
