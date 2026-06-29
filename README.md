# gRPC Learning Project

A simple gRPC example with a **UserService** — covers GetUser, CreateUser, and ListUsers RPCs.

## Project Structure

```
├── proto/
│   └── user.proto          # Service contract (source of truth)
├── user-service/
│   └── server.py           # gRPC server
├── client-service/
│   └── client.py           # gRPC client
├── generate_proto.sh       # Code generation script
└── requirements.txt
```

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Python code from the proto file
```bash
bash generate_proto.sh
```
This creates `proto/user_pb2.py` and `proto/user_pb2_grpc.py`.

### 3. Start the server (Terminal 1)
```bash
python user-service/server.py
```

### 4. Run the client (Terminal 2)
```bash
python client-service/client.py
```

## How gRPC Works

```
client.py  -->  [gRPC channel]  -->  server.py
               (port 50051)
               (HTTP/2 + Protobuf)
```

1. `.proto` file defines the **contract** (methods + message types)
2. `generate_proto.sh` compiles it into Python classes
3. Server **implements** the service
4. Client calls it like a **local function** — gRPC handles the network
