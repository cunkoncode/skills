# Toolshed

The service behind the neighbourhood tool library. Members borrow tools for fourteen days, and the desk hands them out.

`./build.sh` fetches the shared kernel into `shared/` and builds the service. The service listens behind the gateway, which checks the signature of the token and passes the member as the headers `X-Member` and `X-Role`.

The rules for the code are in [docs/conventions.md](docs/conventions.md).
