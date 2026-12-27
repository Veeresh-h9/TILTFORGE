#!/bin/sh
cd "$(dirname "$0")"
SERVE_FRONTEND=1 node backend/server.cjs
