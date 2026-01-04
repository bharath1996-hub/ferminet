"""Configuration for Nitrogen Dissociation Curve.

Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Figure 4
This reproduces the N2 dissociation curve showing FermiNet's accuracy
compared to CCSD(T) and FCI across the entire dissociation coordinate.

The figure shows calculations at multiple bond lengths from equilibrium
(~1.1 Å) to complete dissociation (~4.0 Å).

Usage:
    ferminet --config paper_reproductions/pfau_2020_prresearch/figure_nitrogen_dissociation/config_n2_dissociation.py \
             --config.system.bond_length_multiple 1.0 \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000

Bond length multiples to use for full dissociation curve:
    0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.0, 2.2, 2.5, 3.0, 3.5, 4.0
"""

import re
from ferminet import base_config
from ferminet.utils import system


# Equilibrium N2 bond length from G3 dataset (angstrom)
N2_EQUILIBRIUM_BOND_LENGTH = 1.129978


def molecule(cfg):
  """Creates N2 molecule at specified bond length."""
  # Calculate actual bond length
  bond_length = N2_EQUILIBRIUM_BOND_LENGTH * cfg.system.bond_length_multiple

  # Position atoms symmetrically along x-axis
  pos = bond_length / 2
  atom_coords = ((-pos, 0., 0.), (pos, 0., 0.))

  cfg.system.molecule = [
      system.Atom(symbol='N', coords=coord, units='angstrom')
      for coord in atom_coords
  ]

  # N2 has 14 electrons total, unpaired for stretched geometries
  if not cfg.system.electrons:
    # Use singlet (7,7) for equilibrium, might need triplet for stretched
    cfg.system.electrons = (7, 7)

  return cfg


def get_config():
  """Returns config for N2 dissociation curve."""
  cfg = base_config.default()

  # System configuration
  cfg.system.bond_length_multiple = 1.0  # Multiple of equilibrium bond length
  cfg.system.molecule_name = 'N2'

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
    cfg.system.set_molecule = molecule
    cfg.config_module = '.config_n2_dissociation'

  return cfg
