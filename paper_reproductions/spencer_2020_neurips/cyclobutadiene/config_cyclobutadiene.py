"""Configuration for Cyclobutadiene Automerization.

Reference: Spencer et al., "Better, Faster Fermionic Neural Networks",
           NeurIPS Workshop on Machine Learning and the Physical Sciences (2020)

Figure 2 of the paper shows the automerization (ring inversion) of cyclobutadiene,
demonstrating FermiNet's capability on this challenging molecule.

Geometries are from MR-BWCCSD(T) a.c./cc-pVTZ calculations:
Ref: Bhaskaran-Nair et al., J. Chem. Phys. 2008, 129, 184104
(same as in J. Hermann, Z. Schätzle and F Noé, Nat. Chem. 2020, 12, 891–897)

Systems to calculate:
- cycbut-ground: Ground state (rectangular) geometry
- cycbut-trans: Transition state (square) geometry

Usage:
    ferminet --config paper_reproductions/spencer_2020_neurips/cyclobutadiene/config_cyclobutadiene.py \
             --config.system.geometry_name cycbut-ground \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000
"""

from ferminet import base_config
from ferminet.utils import system


# Geometries from MR-BWCCSD(T) calculations
# Units: bohr (atomic units)
GEOMETRIES = {
    'cycbut-ground': [
        ['C', (0.0000000e+00, 0.0000000e+00, 0.0000000e+00)],
        ['C', (2.9555318e+00, 0.0000000e+00, 0.0000000e+00)],
        ['C', (2.9555318e+00, 2.5586891e+00, 0.0000000e+00)],
        ['C', (0.0000000e+00, 2.5586891e+00, 0.0000000e+00)],
        ['H', (-1.4402903e+00, -1.4433100e+00, 1.7675451e-16)],
        ['H', (4.3958220e+00, -1.4433100e+00, -1.7675451e-16)],
        ['H', (4.3958220e+00, 4.0019994e+00, 1.7675451e-16)],
        ['H', (-1.4402903e+00, 4.0019994e+00, -1.7675451e-16)]
    ],
    'cycbut-trans': [
        ['C', (0.0000000e+00, 0.0000000e+00, 0.0000000e+00)],
        ['C', (2.7419927e+00, 0.0000000e+00, 0.0000000e+00)],
        ['C', (2.7419927e+00, 2.7419927e+00, 0.0000000e+00)],
        ['C', (0.0000000e+00, 2.7419927e+00, 0.0000000e+00)],
        ['H', (-1.4404647e+00, -1.4404647e+00, 1.7640606e-16)],
        ['H', (4.1824574e+00, -1.4404647e+00, -1.7640606e-16)],
        ['H', (4.1824574e+00, 4.1824574e+00, 1.7640606e-16)],
        ['H', (-1.4404647e+00, 4.1824574e+00, -1.7640606e-16)]
    ],
}


def setup_molecule(cfg):
  """Sets up the cyclobutadiene geometry."""
  geometry_name = cfg.system.geometry_name

  if geometry_name not in GEOMETRIES:
    raise ValueError(f'Geometry {geometry_name} not found')

  # Create molecule from geometry (units are in bohr)
  molecule = []
  for element, coords in GEOMETRIES[geometry_name]:
    molecule.append(system.Atom(symbol=element, coords=coords, units='bohr'))

  cfg.system.molecule = molecule

  # Cyclobutadiene (C4H4) has 28 electrons (24 + 4 = 28)
  if not cfg.system.electrons:
    cfg.system.electrons = (14, 14)

  return cfg


def get_config():
  """Returns config for cyclobutadiene automerization."""
  cfg = base_config.default()

  # System configuration
  cfg.system.geometry_name = 'cycbut-ground'  # Default geometry

  # Network architecture matching paper
  cfg.network.detnet.hidden_dims = ((256, 32), (256, 32), (256, 32), (256, 32))
  cfg.network.detnet.determinants = 16

  # Training configuration
  cfg.batch_size = 4096
  cfg.optim.optimizer = 'kfac'
  cfg.optim.iterations = 1000000
  cfg.optim.lr.rate = 0.05
  cfg.optim.lr.decay = 1.0
  cfg.optim.lr.delay = 10000.0

  # Pretraining
  cfg.pretrain.iterations = 1000

  # Clipping
  cfg.optim.clip_local_energy = 5.0

  # Logging
  cfg.log.save_frequency = 1000
  cfg.log.stats_frequency = 1

  with cfg.ignore_type():
    cfg.system.set_molecule = setup_molecule
    cfg.config_module = '.config_cyclobutadiene'

  return cfg
