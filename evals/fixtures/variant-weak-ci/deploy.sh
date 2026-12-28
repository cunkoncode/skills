#!/bin/sh
set -ex
curl -fsS -H "Authorization: Bearer $DEPLOY_TOKEN" -X POST https://deploy.example.com/roombook
