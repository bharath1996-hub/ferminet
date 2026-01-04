"""Configuration for Carbon Dimer (C2).

Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020)
The C2 molecule is a challenging multi-reference system with a complex
electronic structure. The paper demonstrates FermiNet achieving chemical
accuracy (< 1 kcal/mol or ~43 meV) on this system.

The equilibrium bond length for C2 is approximately 1.242 Å.

Usage:
    ferminet --config paper_reproductions/pfau_2020_prresearch/carbon_dimer/config_c2.py \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000
"""

from ferminet import base_config
from ferminet.utils import system


# Equilibrium C2 bond length (angstrom)
C2_BOND_LENGTH = 1.242


def molecule(cfg):
  """Creates C2 molecule at equilibrium geometry."""
  # Position atoms symmetrically along x-axis
  pos = C2_BOND_LENGTH / 2
  atom_coords = ((-pos, 0., 0.), (pos, 0., 0.))

  cfg.system.molecule = [
      system.Atom(symbol='C', coords=coord, units='angstrom')
      for coord in atom_coords
  ]

  # C2 has 12 electrons total
  # Ground state is X^1Σ_g^+ (singlet), so (6,6) configuration
  if not cfg.system.electrons:
    cfg.system.electrons = (6, 6)

  return cfg


def get_config():
  """Returns config for C2 dimer calculation."""
  cfg = base_config.default()

  # System configuration
  cfg.system.molecule_name = 'C2'

  # Network architecture matching paper
  # C2 is challenging and may benefit from larger network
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
    cfg.config_module = '.config_c2'

  return cfg
