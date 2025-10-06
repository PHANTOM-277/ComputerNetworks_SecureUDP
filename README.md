# Secure Datagram Communication via TCP Verification

## Project Overview

This project implements a **hybrid client-server communication model** designed to leverage the speed and low latency of **User Datagram Protocol (UDP)** while enforcing the security and authentication guarantees of **Transmission Control Protocol (TCP)**.

The solution addresses the critical security gap in traditional UDP communication, where unauthorized clients can easily send datagrams (e.g., for spoofing or Denial-of-Service attacks) due to the protocol's connectionless nature.

---

## The Hybrid Solution

We separate the roles of the two protocols to achieve a balance between security and performance:

1.  **TCP for Verification (Control Plane):** Clients must first establish a reliable TCP connection with the server. During this secure handshake, the client registers its intended UDP address (IP and port).
2.  **UDP for Data (Data Plane):** Once verified, the client switches to UDP for high-speed, low-latency message transmission.
3.  **Server-Side Validation:** The server's UDP listener checks the source address of every incoming datagram against a synchronized **verified-clients list**. Unverified traffic is discarded.

This approach preserves UDP's performance advantage without having to re-implement TCP's complex reliability features (like sequencing and retransmissions) on top of UDP.

---

## Technology Stack

* **Language:** Python 3.x
* **Networking:** Standard `socket` library (TCP, UDP)
* **Concurrency:** `threading` library for concurrent client handling
    * **Mutex:** Used for thread synchronization to safely manage the shared `verified_clients` data structure.
    * **Daemon Thread:** A dedicated background thread runs the UDP listener.
* **Topology:** Client-Server using Star Topology.

---

## Step-by-Step Working Flow

The system involves two concurrent connections for each client:

### Client Registration (TCP - Secure Channel)

1.  **Connect:** The client establishes a connection to the server's TCP listening socket (`HOST:PORT_TCP`).
2.  **Exchange:** The client sends its chosen UDP port number over the secure TCP connection.
3.  **Register:** The server's TCP handler thread locks the shared resource, registers the tuple (`Client_IP`, `Client_UDP_Port`) in the `connected_clients` list, and keeps the TCP connection open (acting as a heartbeat/control channel).

### Data Communication (UDP - Fast Channel)

1.  **Transmit:** The client sends application data as UDP datagrams to the server's UDP listening socket (`HOST:PORT_UDP`).
2.  **Verify:** The server's daemon UDP listener thread receives the datagram, checks the datagram's source address against the verified list (using the mutex lock for safe access).
3.  **Process/Discard:** Datagrams from verified sources are processed; datagrams from unverified sources (e.g., `fake_client.py`) are flagged and discarded, demonstrating protection against unauthorized traffic.

---

## How to Run the Project

This project is designed to run locally on a single machine using different ports (`127.0.0.1`).

**1. Setup Environment**

Ensure you have Python 3.x installed.

**2. Start the Server**

The server will initialize both TCP and UDP sockets and start the background UDP listener thread.

```bash
python3 server.py
```

**3. Run Verified Clients**

Start one or more instances of the client. Each will perform the TCP registration before sending UDP data.
Remember to use different port numbers for different clients.

```bash
# Run in a new terminal window
python3 client.py 
# Example: python3 client.py 
```

**4. Test Unverified Traffic**

Run the fake client to verify that your security mechanism works. The server should report these messages as "Unverified."

```bash
# Run in a new terminal window
python3 fake_client.py
```

### Expected Output

The server will print messages clearly distinguishing between authenticated and rejected traffic:

```
[UDP Listener] Verified client [IP:Port]: <message from client.py>
[UDP Listener] **Unverified client** [IP:Port]: <message from fake_client.py>
```
