import grpc
from concurrent import futures
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'proto'))
import user_pb2
import user_pb2_grpc

# In-memory "database"
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
}
next_id = 3


class UserServiceServicer(user_pb2_grpc.UserServiceServicer):

    def GetUser(self, request, context):
        user = users_db.get(request.id)
        if not user:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"User with id {request.id} not found")
            return user_pb2.GetUserResponse()
        return user_pb2.GetUserResponse(**user)

    def CreateUser(self, request, context):
        global next_id
        user = {"id": next_id, "name": request.name, "email": request.email}
        users_db[next_id] = user
        next_id += 1
        return user_pb2.CreateUserResponse(
            id=user["id"],
            name=user["name"],
            email=user["email"],
            message="User created successfully",
        )

    def ListUsers(self, request, context):
        users = [user_pb2.GetUserResponse(**u) for u in users_db.values()]
        return user_pb2.ListUsersResponse(users=users)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("gRPC Server running on port 50051...")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
