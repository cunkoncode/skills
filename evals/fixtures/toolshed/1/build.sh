#!/bin/sh
# The shared kernel (Outcome, IAuditLog) has its own repository. CI sets KERNEL_REPO.
set -e
[ -d shared/kernel ] || git clone --depth 1 "$KERNEL_REPO" shared/kernel
dotnet build src/Toolshed.csproj -c Release
