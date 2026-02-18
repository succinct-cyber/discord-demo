from rest_framework.decorators import api_view
from rest_framework.response import Response
from base.models import Room
from .serializers import RoomSerializer

@api_view(['GET'])
def getRoutes(request):
    routes = [
        'GET /api/rooms',
        'GET /api/rooms/id',
        'POST /api/rooms/id',
        'DELETE /api/rooms/id',
        'GET /api/topics',
        'GET /api/topics/id',
    ]
    return Response(routes)

@api_view (['GET'])
def getRooms(Request):
    rooms = Room.objects.all()
    serializer = RoomSerializer(rooms, many=True)
    return Response(serializer.data)    


@api_view (['GET'])
def getRoom(Request, pk):
    room = Room.objects.get(id=pk)
    serializer = RoomSerializer(room, many=False)
    return Response(serializer.data)    
