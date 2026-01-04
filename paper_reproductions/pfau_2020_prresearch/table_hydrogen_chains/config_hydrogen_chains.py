"""Configuration for Hydrogen Chains (H4, H6, H8, H10).

Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020), Table VI
This reproduces calculations for linear hydrogen chains with varying lengths
and inter-atomic separations. These are challenging strongly-correlated systems.

The paper studies chains of 4, 6, 8, and 10 hydrogen atoms arranged linearly
with inter-atomic distance of 1.4 Å (well-separated regime).

Usage:
    ferminet --config paper_reproductions/pfau_2020_prresearch/table_hydrogen_chains/config_hydrogen_chains.py \
             --config.system.natoms 10 \
             --config.system.bond_length 1.4 \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000

For different chain lengths, use --config.system.natoms 4, 6, 8, or 10
"""

from ferminet import base_config
from ferminet.utils import system
import ml_collections


def set_geometry(cfg):
  """Creates linear hydrogen chain geometry."""
  # Position atoms along x-axis, centered at origin
  start = -(cfg.system.bond_length * (cfg.system.natoms - 1)) / 2
  atom_position = lambda i: (start + i * cfg.system.bond_length, 0, 0)

  cfg.system.molecule = [
      system.Atom(symbol='H', coords=atom_position(i), units='angstrom')
      for i in range(cfg.system.natoms)
  ]

  # Set electron configuration
  nalpha = cfg.system.natoms // 2
  cfg.system.electrons = (nalpha, cfg.system.natoms - nalpha)

  return cfg


def get_config():
  """Returns config for hydrogen chain calculations."""
  cfg = base_config.default()

  # System configuration
  cfg.system.natoms = 10  # Number of H atoms (4, 6, 8, or 10)
  cfg.system.bond_length = 1.4  # Inter-atomic distance in angstrom

  # Network architecture matching paper
  # Larger chains may need larger networks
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
    cfg.system.set_molecule = set_geometry
    cfg.config_module = '.config_hydrogen_chains'

  return cfg
