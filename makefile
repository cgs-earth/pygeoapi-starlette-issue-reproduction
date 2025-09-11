# Variables
PYGEOAPI_CONFIG = pygeoapi.config.yml
PYGEOAPI_OPENAPI = local.openapi.yml

# install dependencies
# this project uses uv to manage dependencies
deps:
	uv sync --all-groups --locked --all-packages

# serve the api (requires redis to be running)
dev: 
	uv run pygeoapi openapi generate $(PYGEOAPI_CONFIG) --output-file $(PYGEOAPI_OPENAPI)
	PYGEOAPI_CONFIG=$(PYGEOAPI_CONFIG) PYGEOAPI_OPENAPI=$(PYGEOAPI_OPENAPI) uv run pygeoapi serve --starlette