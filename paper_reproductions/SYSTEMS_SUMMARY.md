# Complete Systems Summary

This document provides a comprehensive list of all systems to be calculated for reproducing the FermiNet papers.

## Paper 1: Pfau et al., Phys. Rev. Research 2, 033429 (2020)

### Table I - First-Row Atoms

| Atom | Z | Electrons | Spin Config | Expected Runtime |
|------|---|-----------|-------------|------------------|
| H    | 1 | 1         | (1,0)       | 6-12 hours       |
| He   | 2 | 2         | (1,1)       | 8-16 hours       |
| Li   | 3 | 3         | (2,1)       | 10-18 hours      |
| Be   | 4 | 4         | (2,2)       | 12-20 hours      |
| B    | 5 | 5         | (3,2)       | 14-22 hours      |
| C    | 6 | 6         | (4,2)       | 16-24 hours      |
| N    | 7 | 7         | (4,3)       | 18-28 hours      |
| O    | 8 | 8         | (5,3)       | 20-32 hours      |
| F    | 9 | 9         | (5,4)       | 22-36 hours      |
| Ne   | 10| 10        | (5,5)       | 24-40 hours      |

**Total: 10 calculations**

### Table II - Molecules

| Molecule       | Formula  | Electrons | Geometry              | Expected Runtime |
|----------------|----------|-----------|----------------------|------------------|
| Lithium Hydride| LiH      | (2,2)     | Diatomic, 1.64 Å     | 24-36 hours      |
| Methane        | CH4      | (5,5)     | Tetrahedral          | 30-48 hours      |
| Ammonia        | NH3      | (5,5)     | Pyramidal            | 30-48 hours      |
| Water          | H2O      | (5,5)     | Bent                 | 28-42 hours      |
| Ethene         | C2H4     | (8,8)     | Planar               | 36-60 hours      |
| Ozone          | O3       | (12,12)   | Bent                 | 40-72 hours      |
| Ethanol        | C2H5OH   | (13,13)   | 3D organic           | 48-72 hours      |
| Bicyclobutane  | C4H6     | (15,15)   | Strained ring        | 48-72 hours      |

**Total: 8 calculations**

### Figure 4 - Nitrogen Dissociation Curve

| Point | Bond Multiple | Bond Length (Å) | Description              | Expected Runtime |
|-------|--------------|-----------------|--------------------------|------------------|
| 1     | 0.8          | 0.904           | Compressed               | 36-60 hours      |
| 2     | 0.9          | 1.017           | Compressed               | 36-60 hours      |
| 3     | 1.0          | 1.130           | Equilibrium              | 36-60 hours      |
| 4     | 1.1          | 1.243           | Slightly stretched       | 36-60 hours      |
| 5     | 1.2          | 1.356           | Stretched                | 40-64 hours      |
| 6     | 1.3          | 1.469           | Stretched                | 40-64 hours      |
| 7     | 1.4          | 1.582           | Stretched                | 42-66 hours      |
| 8     | 1.5          | 1.695           | Stretched                | 42-66 hours      |
| 9     | 1.6          | 1.808           | Highly stretched         | 44-68 hours      |
| 10    | 1.7          | 1.921           | Highly stretched         | 44-68 hours      |
| 11    | 1.8          | 2.034           | Highly stretched         | 46-70 hours      |
| 12    | 2.0          | 2.260           | Near dissociation        | 48-72 hours      |
| 13    | 2.2          | 2.486           | Near dissociation        | 48-72 hours      |
| 14    | 2.5          | 2.825           | Dissociating             | 50-72 hours      |
| 15    | 3.0          | 3.390           | Dissociating             | 50-72 hours      |
| 16    | 3.5          | 3.955           | Almost dissociated       | 50-72 hours      |
| 17    | 4.0          | 4.520           | Fully dissociated        | 50-72 hours      |

**Total: 17 calculations**

### Table VI - Hydrogen Chains

| System | Atoms | Separation | Total Length | Electrons | Expected Runtime |
|--------|-------|------------|--------------|-----------|------------------|
| H4     | 4     | 1.4 Å      | 4.2 Å        | (2,2)     | 24-40 hours      |
| H6     | 6     | 1.4 Å      | 7.0 Å        | (3,3)     | 32-52 hours      |
| H8     | 8     | 1.4 Å      | 9.8 Å        | (4,4)     | 40-64 hours      |
| H10    | 10    | 1.4 Å      | 12.6 Å       | (5,5)     | 48-72 hours      |

**Total: 4 calculations**

### Carbon Dimer

| System | Formula | Electrons | Bond Length | Description           | Expected Runtime |
|--------|---------|-----------|-------------|-----------------------|------------------|
| C2     | C2      | (6,6)     | 1.242 Å     | Multi-reference       | 48-72 hours      |

**Total: 1 calculation**

**Paper 1 Grand Total: 40 calculations**
**Estimated GPU-hours: 1,500-2,500 hours**

## Paper 2: Spencer et al., arXiv:2011.07125 (2020)

### Figure 1 - Bicyclobutane to Butadiene Transition

| System  | Description                    | Formula | Electrons | Expected Runtime |
|---------|--------------------------------|---------|-----------|------------------|
| bicbut  | Bicyclobutane (reactant)       | C4H6    | (15,15)   | 48-72 hours      |
| con_TS  | Conrotatory transition state   | C4H6    | (15,15)   | 50-74 hours      |
| dis_TS  | Disrotatory transition state   | C4H6    | (15,15)   | 50-74 hours      |
| g-but   | Gauche-butadiene               | C4H6    | (15,15)   | 48-72 hours      |
| gt-TS   | Gauche→trans transition state  | C4H6    | (15,15)   | 50-74 hours      |
| t-but   | Trans-butadiene (product)      | C4H6    | (15,15)   | 48-72 hours      |

**Total: 6 calculations**

### Figure 2 - Cyclobutadiene Automerization

| System         | Description                 | Formula | Electrons | Geometry    | Expected Runtime |
|----------------|-----------------------------|---------|-----------|-------------|------------------|
| cycbut-ground  | Rectangular ground state    | C4H4    | (14,14)   | Rectangular | 48-72 hours      |
| cycbut-trans   | Square transition state     | C4H4    | (14,14)   | Square      | 50-74 hours      |

**Total: 2 calculations**

**Paper 2 Grand Total: 8 calculations**
**Estimated GPU-hours: 400-600 hours**

## Overall Summary

### By System Type

| Category              | Count | Total GPU-hours (est.) |
|----------------------|-------|------------------------|
| Atoms                | 10    | 160-280                |
| Small molecules      | 8     | 240-480                |
| N2 dissociation      | 17    | 680-1,190              |
| Hydrogen chains      | 4     | 144-228                |
| Carbon dimer         | 1     | 48-72                  |
| Organic reactions    | 6     | 288-432                |
| Cyclobutadiene       | 2     | 96-148                 |
| **TOTAL**            | **48**| **1,900-3,100**        |

### By Computational Difficulty

#### Easy (< 24 hours)
- H, He, Li atoms
- Total: 3 systems

#### Medium (24-48 hours)
- Be, B, C, N atoms
- LiH, CH4, NH3, H2O molecules
- H4 chain
- N2 near equilibrium (0.8-1.5×)
- Total: 15 systems

#### Hard (48-72 hours)
- O, F, Ne atoms
- C2H4, O3, C2H5OH, bicyclobutane molecules
- H6, H8, H10 chains
- C2 dimer
- N2 stretched (1.6-4.0×)
- Bicyclobutane-butadiene transition (all 6)
- Cyclobutadiene (both)
- Total: 30 systems

### Resource Planning

For a typical HPC allocation:

**Sequential Execution:**
- Minimum wall-clock time: ~1,900 hours (79 days) on 1 GPU
- Realistic time: ~3,100 hours (129 days) on 1 GPU

**Parallel Execution:**
- With 10 GPUs: 190-310 hours (8-13 days)
- With 20 GPUs: 95-155 hours (4-6.5 days)
- With 48 GPUs: 40-65 hours (1.7-2.7 days)

**Recommended Approach:**
1. Start with atoms (quick validation)
2. Run molecules in parallel
3. Run N2 dissociation as array job
4. Run remaining systems

### Storage Requirements

Per calculation:
- Checkpoints: ~1-5 GB
- Training stats: ~10-50 MB
- Logs: ~1-10 MB

Total storage needed:
- **Minimum:** 50-100 GB (keeping only final checkpoints)
- **Recommended:** 200-300 GB (keeping intermediate checkpoints)
- **Full archive:** 500-1000 GB (all checkpoints + analysis data)

### Expected Outputs

For each system, you will obtain:
- Ground state energy (Hartree)
- Energy variance
- MCMC acceptance rate
- Convergence history
- Final wavefunction parameters

These can be compared directly to Tables and Figures in the papers.

## Validation Metrics

To verify reproduction success, compare your results to the paper:

### Energy Comparison
- **Chemical accuracy:** < 1 kcal/mol (0.0016 Ha or 43 meV)
- **Target accuracy:** Match paper results within error bars

### Convergence Indicators
- Final energy should plateau
- MCMC acceptance: 40-60%
- Energy variance should be stable

### Paper Benchmarks (Examples)

From Pfau et al. 2020:
- **C atom:** −37.845(2) Ha
- **N2 (equilibrium):** −109.533(6) Ha
- **C2:** Chemical accuracy achieved (MAE = 4 meV)

## Special Considerations

### Multi-reference Systems
- C2, N2 (stretched), O2: Require careful convergence monitoring
- May need longer runs (1.5-2× standard time)

### Transition States
- All TS geometries: Higher energy variance expected
- May need tighter clipping or adjusted learning rates

### Large Systems
- Ethanol, bicyclobutane, butadiene: Large memory requirements
- Consider reducing batch size if OOM errors occur

## Priority Order for Limited Resources

If you have limited computational resources, prioritize in this order:

1. **Essential (Paper 1 core results):**
   - First-row atoms (Table I): 10 calculations
   - N2 at equilibrium + 3 stretched points: 4 calculations
   - LiH, CH4, NH3: 3 calculations

2. **Important (Key figures):**
   - Full N2 dissociation curve: 17 calculations
   - Hydrogen chains: 4 calculations
   - C2 dimer: 1 calculation

3. **Complete (Full reproduction):**
   - Remaining Table II molecules: 5 calculations
   - Paper 2 systems: 8 calculations
