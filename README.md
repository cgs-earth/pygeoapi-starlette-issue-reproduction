This is a repo used to demonstrate https://github.com/geopython/pygeoapi/pull/2094 

To reproduce run `make deps && make dev && curl http://localhost:5005/collections/test/items`. You will then see the error `h11._util.LocalProtocolError: Too much data for declared Content-Length` in the server logs