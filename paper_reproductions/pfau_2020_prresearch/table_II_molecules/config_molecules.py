"""Configuration for Table II: Small molecules.

Reference: Pfau et al., Phys. Rev. Research 2, 033429 (2020)
Table II shows ground state energies for molecules:
- LiH (Lithium Hydride)
- CH4 (Methane)
- NH3 (Ammonia)
- H2O (Water)
- C2H4 (Ethene)
- O3 (Ozone)
- C2H5OH (Ethanol)
- Bicyclobutane

These are equilibrium geometries from experimental/computational sources.

Usage:
    ferminet --config paper_reproductions/pfau_2020_prresearch/table_II_molecules/config_molecules.py \
             --config.system.molecule_name CH4 \
             --config.batch_size 4096 \
             --config.optim.iterations 1000000
"""

from ferminet import base_config
from ferminet.utils import system
from pyscf import gto


def get_molecule_geometry(molecule_name):
  """Returns the geometry for standard molecules in Table II."""

  geometries = {
      'LiH': """
      Li 0.0 0.0 0.0
      H  0.0 0.0 1.639999
      """,

      'CH4': """
      C   0.000000  0.000000  0.000000
      H   0.629118  0.629118  0.629118
      H  -0.629118 -0.629118  0.629118
      H  -0.629118  0.629118 -0.629118
      H   0.629118 -0.629118 -0.629118
      """,

      'NH3': """
      N   0.000000  0.000000  0.116489
      H   0.000000  0.938614 -0.271807
      H   0.812984 -0.469307 -0.271807
      H  -0.812984 -0.469307 -0.271807
      """,

      'H2O': """
      O   0.000000  0.000000  0.116489
      H   0.000000  0.758602 -0.465956
      H   0.000000 -0.758602 -0.465956
      """,

      'C2H4': """
      C   0.000000  0.000000  0.665289
      C   0.000000  0.000000 -0.665289
      H   0.000000  0.921384  1.233878
      H   0.000000 -0.921384  1.233878
      H   0.000000  0.921384 -1.233878
      H   0.000000 -0.921384 -1.233878
      """,

      'O3': """
      O   0.000000  0.000000  0.000000
      O   0.000000  1.089033  0.634112
      O   0.000000 -1.089033  0.634112
      """,

      'C2H5OH': """
      C  -0.812499  0.296551  0.000000
      C   0.659943 -0.094990  0.000000
      O   1.415359  1.111472  0.000000
      H  -1.328127  -0.134562  0.884082
      H  -1.328127  -0.134562 -0.884082
      H  -0.983648  1.374216  0.000000
      H   0.924801 -0.695463  0.884082
      H   0.924801 -0.695463 -0.884082
      H   2.342806  0.883819  0.000000
      """,

      'bicyclobutane': """
      C   1.0487346562  0.5208579773  0.2375867187
      C   0.2497284256 -0.7666691493  0.0936474818
      C  -0.1817326465  0.4922777820 -0.6579637266
      C  -1.1430708301 -0.1901383337  0.3048494250
      H   2.0107137141  0.5520589541 -0.2623459977
      H   1.0071921280  1.0672669240  1.1766131856
      H   0.5438033167 -1.7129829738 -0.3260782874
      H  -0.2580605320  0.6268443026 -1.7229636111
      H  -1.3778676954  0.2935640723  1.2498189977
      H  -1.9664163102 -0.7380906148 -0.1402911727
      """,
  }

  if molecule_name not in geometries:
    raise ValueError(f'Molecule {molecule_name} not found in Table II geometries')

  return geometries[molecule_name]


def get_electrons(molecule_name):
  """Returns electron configuration for molecules."""
  electron_configs = {
      'LiH': (2, 2),
      'CH4': (5, 5),
      'NH3': (5, 5),
      'H2O': (5, 5),
      'C2H4': (8, 8),
      'O3': (12, 12),
      'C2H5OH': (13, 13),
      'bicyclobutane': (15, 15),
  }
  return electron_configs.get(molecule_name, None)


def setup_molecule(cfg):
  """Sets up the molecule geometry and electrons."""
  molecule_name = cfg.system.molecule_name
  geometry_str = get_molecule_geometry(molecule_name)

  # Parse geometry string to create molecule
  molecule = []
  for line in geometry_str.strip().split('\n'):
    parts = line.split()
    if len(parts) == 4:
      symbol = parts[0]
      coords = tuple(float(x) for x in parts[1:4])
      molecule.append(system.Atom(symbol=symbol, coords=coords, units='angstrom'))

  cfg.system.molecule = molecule

  # Set electrons if not already set
  if not cfg.system.electrons:
    electrons = get_electrons(molecule_name)
    if electrons:
      cfg.system.electrons = electrons

  return cfg


def get_config():
  """Returns config for reproducing Table II molecules."""
  cfg = base_config.default()

  # System configuration
  cfg.system.molecule_name = 'CH4'  # Default, override with --config.system.molecule_name

  # Network architecture matching paper
  cfg.network.detnet.hidden_dims = ((256, 32), (256, 32), (256, 32), (256, 32))
  cfg.network.detnet.determinants = 16  # 16 determinants as in paper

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
    cfg.config_module = '.config_molecules'

  return cfg
