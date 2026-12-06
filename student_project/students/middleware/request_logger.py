class RequestLoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("=== Request Log ===")
        print("Method:", request.method)
        print("Path:", request.path)
        response = self.get_response(request)
        print("Status Code:", response.status_code)
        print("===================")
        return response