#!/bin/bash
# Script to run all atoms from Table I of Pfau et al. 2020
# Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table I
#
# This reproduces ground state energy calculations for first-row atoms.
# Each calculation should be run on a separate GPU/node on your HPC system.

# Array of atoms to calculate
atoms=("H" "He" "Li" "Be" "B" "C" "N" "O" "F" "Ne")

# Base configuration file
config_file="paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py"

# Output directory
output_base="results/table_I_atoms"
mkdir -p ${output_base}

# Loop through all atoms
for atom in "${atoms[@]}"; do
    echo "Setting up calculation for atom: ${atom}"

    output_dir="${output_base}/${atom}"
    mkdir -p ${output_dir}

    echo "Output directory: ${output_dir}"
    echo "Command:"
    echo "  ferminet --config ${config_file} \\"
    echo "           --config.system.atom ${atom} \\"
    echo "           --config.batch_size 4096 \\"
    echo "           --config.optim.iterations 1000000 \\"
    echo "           --config.log.save_path ${output_dir}"
    echo ""

    # Uncomment to actually run (or submit to your HPC scheduler)
    # ferminet --config ${config_file} \
    #          --config.system.atom ${atom} \
    #          --config.batch_size 4096 \
    #          --config.optim.iterations 1000000 \
    #          --config.log.save_path ${output_dir}
done

echo "All atom calculations configured."
echo "Edit this script to uncomment the ferminet command to run,"
echo "or use the provided SLURM/PBS scripts to submit to HPC."
