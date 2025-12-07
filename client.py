import requests, socket


response = requests.get(url=f"http://{socket.gethostbyname(socket.gethostname())}:34000")

if response.status_code == 200:
    print(response.json())
else:
    print("Error")
    print(response)