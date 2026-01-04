#!/bin/bash
#PBS -N ferminet_atoms
#PBS -o logs/ferminet_atoms_${PBS_JOBID}_${PBS_ARRAYID}.out
#PBS -e logs/ferminet_atoms_${PBS_JOBID}_${PBS_ARRAYID}.err
#PBS -t 0-9
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=48:00:00
#PBS -l mem=64gb

# PBS/Torque submission script for Table I atoms
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table I
#
# This is a template for PBS/Torque HPC systems.
# Adjust the resource requests above based on your system.
#
# Usage: qsub submit_atoms_pbs.sh

# Load required modules (adjust for your HPC system)
# module load python/3.9
# module load cuda/11.0
# module load cudnn/8.0

# Activate virtual environment
# source ~/venv/ferminet/bin/activate

# Change to submission directory
cd $PBS_O_WORKDIR

# Array of atoms matching Table I
atoms=("H" "He" "Li" "Be" "B" "C" "N" "O" "F" "Ne")

# Get the atom for this array task
atom=${atoms[$PBS_ARRAYID]}

echo "=========================================="
echo "Running FermiNet for atom: ${atom}"
echo "PBS Job ID: ${PBS_JOBID}"
echo "PBS Array ID: ${PBS_ARRAYID}"
echo "Node: $(hostname)"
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
