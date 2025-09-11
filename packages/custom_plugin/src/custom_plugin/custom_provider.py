# Copyright 2025 Lincoln Institute of Land Policy
# SPDX-License-Identifier: MIT

import logging
from pygeoapi.provider.base import BaseProvider, ProviderNoDataError
from pygeoapi.util import crs_transform

LOGGER = logging.getLogger(__name__)


class CustomProvider(BaseProvider):
    """Custom Provider for OGC API Features"""

    def __init__(self, provider_def):
        super().__init__(provider_def)
        self.get_fields()

    def items(
        self,
        **kwargs,  # other implicit args added by pygeoapi
    ):
        
        # this should throw an error cleanly, but with starlette it throws other content errors
        # due to deviations from the http spec
        raise ProviderNoDataError

    @crs_transform
    def query(self, **kwargs):
        return self.items(**kwargs)

    def get(self, identifier, **kwargs):
        return self.items(itemId=identifier, bbox=[], **kwargs)

    def get_fields(self, **kwargs):
        return {}
