from django.http import HttpResponse

def hello(request):

    # Display Hello World in bold and larger font size
    return HttpResponse("""
        <h1>Hello World</h1>
        <p>Welcome to my First Django Project</p>
    """)

