#!/bin/bash

set -e

cd backend
uvicorn app.main:app --reload