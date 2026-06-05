from rest_framework.views import APIView
from rest_framework.response import Response

from .orchestrator import Orchestrator

orchestrator = Orchestrator()


class AgentChatView(APIView):

    def post(self, request):

        query = request.data.get("query")

        result = orchestrator.route(query)

        return Response(result)