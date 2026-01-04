"""Configuration for Table I: First-row atoms (H through Ne).

Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020)
Table I shows ground state energies for atoms H, He, Li, Be, B, C, N, O, F, Ne.

This config file allows running FermiNet calculations for any first-row atom
to reproduce the results in Table I of the paper.

Usage:
    ferminet --config paper_reproductions/pfau_2020_prresearch/table_I_atoms/config_atoms.py \
             --config.system.atom H \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000

To reproduce all atoms in Table I, run for each:
    H, He, Li, Be, B, C, N, O, F, Ne
"""

from ferminet import base_config
from ferminet.utils import elements
from ferminet.utils import system
import ml_collections


def adjust_nuclear_charge(cfg):
  """Sets the molecule, nuclear charge electrons for the atom."""
  if cfg.system.molecule:
    atom = cfg.system.molecule[0]
  else:
    atom = system.Atom(symbol=cfg.system.atom, coords=(0, 0, 0))

  if abs(cfg.system.delta_charge) > 1.e-8:
    nuclear_charge = atom.charge + cfg.system.delta_charge
    cfg.system.molecule = [
        system.Atom(atom.symbol, atom.coords, nuclear_charge)
    ]
  else:
    cfg.system.molecule = [atom]

  if not cfg.system.electrons:
    atomic_number = elements.SYMBOLS[atom.symbol].atomic_number
    if 'charge' in cfg.system:
      atomic_number -= cfg.system.charge
    if ('spin_polarisation' in cfg.system
        and cfg.system.spin_polarisation is not None):
      spin_polarisation = cfg.system.spin_polarisation
    else:
      spin_polarisation = elements.ATOMIC_NUMS[atomic_number].spin_config
    nalpha = (atomic_number + spin_polarisation) // 2
    cfg.system.electrons = (nalpha, atomic_number - nalpha)

  return cfg


def get_config():
  """Returns config for reproducing Table I atoms."""
  cfg = base_config.default()

  # System configuration
  cfg.system.atom = 'Li'  # Default atom, override with --config.system.atom
  cfg.system.charge = 0
  cfg.system.delta_charge = 0.0
  cfg.system.spin_polarisation = ml_collections.FieldReference(
      None, field_type=int)

  # Network architecture matching paper
  cfg.network.detnet.hidden_dims = ((256, 32), (256, 32), (256, 32), (256, 32))
  cfg.network.detnet.determinants = 16  # 16 determinants as in paper

  # Training configuration
  cfg.batch_size = 4096  # Batch size from paper
  cfg.optim.optimizer = 'kfac'  # KFAC optimizer as used in paper
  cfg.optim.iterations = 1000000  # 1M iterations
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
    cfg.system.set_molecule = adjust_nuclear_charge
    cfg.config_module = '.config_atoms'

  return cfg
