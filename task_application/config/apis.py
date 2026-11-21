from rest_framework.decorators import api_view
from rest_framework.response import Response


"""
A View is a function that handles a request and returns a response.

@api_view is a decorator that tells Django Rest Framework that this is an API view.
It is used to define the HTTP methods that are allowed for the view.
In this case, we are allowing the GET method.
"""

@api_view(['POST', 'GET'])
def my_api(request):
    """
    This is a test API
    """
    print("Hello World")
    return Response("Hello, from Django")


# In regular python, we would call the function like this:
# my_api(my_request)