"""
Skeleton Neuron Analysis Toolkit for Python
==================================

SNAT is a Python module integrating neuron analysis algorithms in the tightly-knit world of scientific Python
packages (numpy, scipy, matplotlib).

See http://****** for complete documentation.
"""

import snat.datasets
import snat.projection
import snat.neuron
import snat.brain_region
import snat.distance
import snat.plot
import snat.cluster
import snat.neuron_tree


__all__ = [
    "neuron",
    "projection",
    "brain_region",
    "datasets",
    "plot",
    "cluster",
    "neuron_tree",
]
