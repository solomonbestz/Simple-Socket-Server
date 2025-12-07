# Simple HTTP Server and Client

A minimal HTTP server implementation in Python that responds with a JSON message and a client that requests it.

## Project Structure

```
.
├── server.py        # Custom HTTP server implementation
├── client.py        # HTTP client using requests library
└── README.md        # This file
```

## Features

- **Custom HTTP Server**: Handles incoming connections and sends JSON responses
- **Proper HTTP Format**: Sends correctly formatted HTTP responses with headers
- **JSON Responses**: Returns JSON data with proper Content-Type header
- **Automatic IP Discovery**: Uses the machine's local IP address
- **Simple Client**: Uses `requests` library to test the server

## Requirements

- Python 3.6+
- `requests` library (for client only)

## Installation

```bash
# Clone or download the project files

# Install required package (for client)
pip install requests
```

## Usage

### 1. Start the Server

```bash
python server.py
```

The server will:
- Create and bind a socket to your local IP address on port 34000
- Print the address it's listening on
- Wait for incoming connections
- Send a JSON response to every connection and close it

### 2. Run the Client

In a separate terminal:

```bash
python client.py
```

The client will:
- Send an HTTP GET request to the server
- Parse the JSON response
- Print the message if successful, or show an error

## Example Output

**Server:**
```
Created the socket
Binded the port and address to socket
Listening at 192.168.1.100:34000
```

**Client:**
```
{'message': 'Hello from server'}
```

## Technical Details

### Server Implementation
- Creates a TCP socket using `socket.AF_INET` and `socket.SOCK_STREAM`
- Binds to all available network interfaces
- Listens for up to 5 simultaneous connections
- Sends properly formatted HTTP 200 responses with:
  - Content-Type: application/json
  - Correct Content-Length header
  - JSON message body

### Client Implementation
- Uses the `requests` library for HTTP requests
- Automatically discovers the server's IP address
- Handles HTTP status codes
- Parses JSON responses

## Troubleshooting

1. **Port already in use**: Change the port in both server.py and client.py
2. **Connection refused**: Make sure the server is running before starting the client
3. **Firewall issues**: Ensure port 34000 is open on your machine
4. **JSON decode error**: Verify the server is sending valid JSON

## Limitations

- Server handles one request at a time (sequential processing)
- No request parsing or routing
- Fixed response content
- No persistent connections (HTTP/1.0 style)
- No error handling for malformed requests

## Future Improvements

- Add threading for concurrent connections
- Parse HTTP request methods and paths
- Add routing for different endpoints
- Support query parameters
- Add logging
- Implement graceful shutdown

## Code Overview

### Key Functions in `server.py`:
- `create_socket()`: Creates the server socket
- `bind_socket()`: Binds to the specified address and port
- `listen_for_connection()`: Starts listening for connections
- `accept_connection()`: Accepts incoming client connections
- `send_message()`: Sends HTTP response with JSON payload

### Key Functions in `client.py`:
- `requests.get()`: Sends HTTP GET request to server
- `response.json()`: Parses JSON response from server

## License

This project is for educational purposes. Feel free to use and modify.
