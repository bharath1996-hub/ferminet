#!/bin/bash
#PBS -N ferminet_molecules
#PBS -o logs/ferminet_molecules_${PBS_JOBID}_${PBS_ARRAYID}.out
#PBS -e logs/ferminet_molecules_${PBS_JOBID}_${PBS_ARRAYID}.err
#PBS -t 0-7
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=72:00:00
#PBS -l mem=128gb

# PBS/Torque submission script for Table II molecules
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table II
#
# Usage: qsub submit_molecules_pbs.sh

# Change to submission directory
cd $PBS_O_WORKDIR

# Array of molecules matching Table II
molecules=("LiH" "CH4" "NH3" "H2O" "C2H4" "O3" "C2H5OH" "bicyclobutane")

# Get the molecule for this array task
molecule=${molecules[$PBS_ARRAYID]}

echo "=========================================="
echo "Running FermiNet for molecule: ${molecule}"
echo "PBS Job ID: ${PBS_JOBID}"
echo "PBS Array ID: ${PBS_ARRAYID}"
echo "Node: $(hostname)"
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
