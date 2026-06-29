#!/bin/bash
# Run this once to generate Python code from the .proto file
python -m grpc_tools.protoc \
  -I./proto \
  --python_out=./proto \
  --grpc_python_out=./proto \
  ./proto/user.proto

echo "Proto files generated in ./proto/"
