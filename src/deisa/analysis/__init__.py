###################################################################################################
# Copyright (c) 2026 Commissariat a l'énergie atomique et aux énergies alternatives (CEA)
# SPDX-License-Identifier: MIT
###################################################################################################
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("mergeable-pca")  # installed version
except PackageNotFoundError:
    from deisa.analysis.__version__ import __version__  # fallback

from deisa.analysis.mergeable_pca import (
    MergeablePCA,
    PCASummary,
    local_pca,
    local_pca_from_chunk,
    merge_pca,
    merge_tree,
)

__all__ = [
    "MergeablePCA",
    "PCASummary",
    "__version__",
    "local_pca",
    "local_pca_from_chunk",
    "merge_pca",
    "merge_tree",
]
