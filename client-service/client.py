import grpc
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'proto'))
import user_pb2
import user_pb2_grpc


def run():
    channel = grpc.insecure_channel("localhost:50051")
    stub = user_pb2_grpc.UserServiceStub(channel)

    print("=" * 40)
    print("1. LIST all users")
    print("=" * 40)
    response = stub.ListUsers(user_pb2.ListUsersRequest())
    for user in response.users:
        print(f"  [{user.id}] {user.name} - {user.email}")

    print("\n" + "=" * 40)
    print("2. GET user with id=1")
    print("=" * 40)
    response = stub.GetUser(user_pb2.GetUserRequest(id=1))
    print(f"  Found: {response.name} ({response.email})")

    print("\n" + "=" * 40)
    print("3. CREATE a new user")
    print("=" * 40)
    response = stub.CreateUser(
        user_pb2.CreateUserRequest(name="Charlie", email="charlie@example.com")
    )
    print(f"  {response.message}: [{response.id}] {response.name}")

    print("\n" + "=" * 40)
    print("4. LIST users again (should include Charlie)")
    print("=" * 40)
    response = stub.ListUsers(user_pb2.ListUsersRequest())
    for user in response.users:
        print(f"  [{user.id}] {user.name} - {user.email}")

    print("\n" + "=" * 40)
    print("5. GET non-existent user (id=99) - error handling")
    print("=" * 40)
    try:
        stub.GetUser(user_pb2.GetUserRequest(id=99))
    except grpc.RpcError as e:
        print(f"  Error: {e.code()} - {e.details()}")


if __name__ == "__main__":
    run()
