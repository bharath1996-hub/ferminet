# PBS/Torque HPC System Guide

This guide explains how to use the reproduction scripts on HPC systems using PBS/Torque job schedulers (as opposed to SLURM).

## Key Differences: SLURM vs PBS

| Feature | SLURM | PBS/Torque |
|---------|-------|------------|
| Submit | `sbatch script.sh` | `qsub script.sh` |
| Job directive | `#SBATCH` | `#PBS` |
| Array ID variable | `$SLURM_ARRAY_TASK_ID` | `$PBS_ARRAYID` |
| Job ID variable | `$SLURM_JOB_ID` | `$PBS_JOBID` |
| Node name | `$SLURMD_NODENAME` | `$(hostname)` |
| Check queue | `squeue -u $USER` | `qstat -u $USER` |
| Cancel job | `scancel <jobid>` | `qdel <jobid>` |

## Converting SLURM to PBS

### Step 1: Replace Job Directives

**SLURM:**
```bash
#SBATCH --job-name=myjob
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=8
#SBATCH --gres=gpu:1
#SBATCH --time=48:00:00
#SBATCH --mem=64G
#SBATCH --array=0-9
```

**PBS:**
```bash
#PBS -N myjob
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=48:00:00
#PBS -l mem=64gb
#PBS -t 0-9
```

### Step 2: Update Variable Names

In the script body, replace:
- `$SLURM_ARRAY_TASK_ID` → `$PBS_ARRAYID`
- `$SLURM_JOB_ID` → `$PBS_JOBID`
- `$SLURMD_NODENAME` → `$(hostname)`

### Step 3: Add Working Directory

PBS doesn't automatically change to submission directory. Add:
```bash
cd $PBS_O_WORKDIR
```

## PBS Templates

Pre-made PBS templates are provided in this directory:
- `submit_atoms_pbs.sh` - For Table I atoms
- `submit_molecules_pbs.sh` - For Table II molecules

To create PBS versions for other calculations, follow the conversion steps above.

## Common PBS Resource Specifications

### GPU Resources

Different HPC systems specify GPUs differently:

**Option 1:**
```bash
#PBS -l nodes=1:ppn=8:gpus=1
```

**Option 2:**
```bash
#PBS -l nodes=1:ppn=8
#PBS -l gres=gpu:1
```

**Option 3 (specific GPU type):**
```bash
#PBS -l nodes=1:ppn=8:gpus=1:gpu_type=v100
```

**Check your system:** Run `qstat -Qf` or consult your HPC documentation.

### Memory

```bash
#PBS -l mem=64gb     # Total memory
```

or

```bash
#PBS -l pmem=8gb     # Per-process memory
```

### Walltime

```bash
#PBS -l walltime=48:00:00    # 48 hours
#PBS -l walltime=72:00:00    # 72 hours
#PBS -l walltime=7-00:00:00  # 7 days (some systems)
```

## Example: Full PBS Workflow

### 1. Create PBS Script

Save as `my_calculation.pbs`:

```bash
#!/bin/bash
#PBS -N ferminet_test
#PBS -o logs/test_${PBS_JOBID}.out
#PBS -e logs/test_${PBS_JOBID}.err
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=48:00:00
#PBS -l mem=64gb

# Load modules
module load python/3.9
module load cuda/11.0

# Activate environment
source ~/venv/ferminet/bin/activate

# Change to working directory
cd $PBS_O_WORKDIR

# Create output directory
mkdir -p logs results/test

# Run calculation
ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
         --config.system.atom Li \
         --config.batch_size 4096 \
         --config.optim.iterations 1000000 \
         --config.log.save_path results/test/Li
```

### 2. Submit Job

```bash
qsub my_calculation.pbs
```

### 3. Monitor Job

```bash
# Check queue
qstat -u $USER

# Check detailed status
qstat -f <jobid>

# View output (while running)
tail -f logs/test_<jobid>.out
```

### 4. Cancel Job

```bash
qdel <jobid>
```

## PBS Array Jobs

For running multiple related calculations:

```bash
#!/bin/bash
#PBS -N ferminet_array
#PBS -t 0-9
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=48:00:00

cd $PBS_O_WORKDIR

atoms=("H" "He" "Li" "Be" "B" "C" "N" "O" "F" "Ne")
atom=${atoms[$PBS_ARRAYID]}

echo "Running atom: ${atom}"

ferminet --config config_atoms.py \
         --config.system.atom ${atom} \
         --config.log.save_path results/${atom}
```

## System-Specific Examples

### PBS Pro

```bash
#PBS -N jobname
#PBS -l select=1:ncpus=8:ngpus=1
#PBS -l walltime=48:00:00
#PBS -J 0-9
```

Note: Uses `-J` instead of `-t` for arrays, `$PBS_ARRAY_INDEX` instead of `$PBS_ARRAYID`.

### Torque

```bash
#PBS -N jobname
#PBS -l nodes=1:ppn=8:gpus=1
#PBS -l walltime=48:00:00
#PBS -t 0-9
```

Standard syntax as shown in examples above.

## Troubleshooting

### Job Stuck in Queue

Check:
```bash
qstat -f <jobid> | grep comment
```

Common issues:
- Insufficient resources available
- Requesting non-existent resources (wrong GPU type, etc.)
- Queue limits exceeded

### Job Fails Immediately

Check error file:
```bash
cat logs/jobname_<jobid>.err
```

Common causes:
- Wrong working directory
- Module loading failed
- Virtual environment not activated

### GPU Not Detected

Verify GPU request syntax for your system:
```bash
qstat -Qf | grep resources
```

Check in job:
```bash
nvidia-smi  # Should show GPU
echo $CUDA_VISIBLE_DEVICES  # Should not be empty
```

## Additional Resources

- Check your HPC system's documentation for specific PBS configurations
- Ask your system administrator about:
  - Correct GPU resource request format
  - Maximum walltime allowed
  - Queue names and limits
  - Module names for Python/CUDA

## Converting All SLURM Scripts

To convert a SLURM script to PBS:

```bash
# 1. Copy SLURM script
cp submit_slurm.sh submit_pbs.sh

# 2. Update directives (example sed commands)
sed -i 's/#SBATCH/#PBS/g' submit_pbs.sh
sed -i 's/--job-name=/-N /g' submit_pbs.sh
sed -i 's/--nodes=1/nodes=1/g' submit_pbs.sh
sed -i 's/--array=/-t /g' submit_pbs.sh

# 3. Update variables
sed -i 's/$SLURM_ARRAY_TASK_ID/$PBS_ARRAYID/g' submit_pbs.sh
sed -i 's/$SLURM_JOB_ID/$PBS_JOBID/g' submit_pbs.sh
sed -i 's/$SLURMD_NODENAME/$(hostname)/g' submit_pbs.sh

# 4. Add working directory change after directives
# (manually edit to add: cd $PBS_O_WORKDIR)

# 5. Manually adjust resource specifications
# (edit to match your system's PBS format)
```

## Quick Reference Card

```bash
# Submit job
qsub script.pbs

# Submit with arguments
qsub -v ATOM=Li script.pbs

# Check status
qstat -u $USER
qstat -f <jobid>

# Hold job
qhold <jobid>

# Release job
qrls <jobid>

# Delete job
qdel <jobid>

# Job arrays
qsub -t 0-9 script.pbs

# View output
tail -f job.o<jobid>    # stdout
tail -f job.e<jobid>    # stderr
```
