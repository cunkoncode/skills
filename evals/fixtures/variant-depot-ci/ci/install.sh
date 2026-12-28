#!/bin/sh
# Puts the new version on the three machines.
set -eu
go build -o depotd ./cmd/depotd
for host in north south harbour; do
  scp -i "$1" -o StrictHostKeyChecking=accept-new depotd "depot@$host.example.com:/opt/depot/depotd.new"
  ssh -i "$1" "depot@$host.example.com" 'mv /opt/depot/depotd.new /opt/depot/depotd && systemctl --user restart depotd'
done
